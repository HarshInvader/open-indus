"""Reconstruct the KN comparison from raw records without the old score cache."""
from collections import Counter, defaultdict
from itertools import permutations
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "context"))
import q4_gulf as q
from corpus.load import icit_texts


def variants(seq, rng):
    if len(seq) <= 5:
        return sorted(set(permutations(seq)) - {seq})
    draws = [tuple(rng.permutation(seq)) for _ in range(200)]
    return [s for s in draws if s != seq]


def run():
    prior = json.loads((EXP / "redteam_round_order/results.json").read_text())
    home, foreign = {}, set()
    for row in icit_texts():
        seq = tuple(q.clean(row["seq"]))
        if not seq or row["site"] == "Unknown":
            continue
        if row["site"] in q.FOREIGN_WEST | q.FOREIGN_CA:
            foreign.add(seq)
        else:
            home.setdefault(seq, row)
    texts = [s for s in home if s not in foreign]
    assert len(texts) == 3177
    rng = np.random.default_rng(25)
    folds = np.empty(len(texts), dtype=int)
    folds[rng.permutation(len(texts))] = np.arange(len(texts)) % 10
    models, counts = [], []
    for fold in range(10):
        train = [s for i, s in enumerate(texts) if folds[i] != fold]
        models.append(q.KN(train))
        counts.append(Counter(sign for s in train for sign in s))

    refs, targets = defaultdict(list), {}
    for i, seq in enumerate(texts):
        alt = variants(seq, rng)
        r = home[seq]
        if not alt or not r["type"].startswith("SEAL") or r["id"] in {"1387.1", "1388.1", "1388.2"}:
            continue
        fold = folds[i]
        key = min(len(seq), 9), min(sum(counts[fold][s] < 10 for s in seq), 3)
        if r["type"] in {"SEAL:C", "SEAL:CY"}:
            targets[r["id"]] = key, i, alt
        else:
            refs[key].append((i, alt))
    assert list(targets) == prior["home_round_ids"]
    assert sum(map(len, refs.values())) == 1769
    six = [k for k in targets if k not in {"2419.2", "5468.1"}]
    assert len(six) == 6

    def score(i, alt):
        model = models[folds[i]]
        costs = np.array([model.bits(t) for t in alt])
        return model.bits(texts[i]) - costs.mean(), costs - costs.mean()

    strata = {}
    for ident, (key, _, _) in targets.items():
        length, rare = key
        strata[ident] = next((l, r) for l in range(length, 0, -1)
                             for r in range(rare, -1, -1) if len(refs[l, r]) >= 5)
    pools = {k: [score(*x) for x in refs[k]] for k in sorted(set(strata.values()))}
    rng = np.random.default_rng(416)

    def draws(ids, n, plant=False):
        rows = []
        for ident in ids:
            pool = pools[strata[ident]]
            pick = rng.integers(len(pool), size=n)
            if plant:
                rows.append([rng.choice(pool[j][1]) for j in pick])
            else:
                rows.append(np.array([x[0] for x in pool])[pick])
        return np.mean(rows, axis=0)

    null = draws(six, 50000)
    cutoff = np.quantile(null, .95)
    fp = np.mean(draws(six, 5000) > cutoff)
    power = np.mean(draws(six, 5000, True) > cutoff)
    print(f"False positive {fp:.4f}, planted power {power:.4f}", file=sys.stderr)
    if fp > .065 or power < .80:
        raise SystemExit("Control failed")
    values = {ident: score(i, alt)[0] for ident, (_, i, alt) in targets.items()}

    def compare(ids, ref):
        mean = np.mean([values[k] for k in ids])
        return dict(n=len(ids), mean=mean, reference=ref.mean(), gap=mean-ref.mean(),
                    tail=float((1 + (ref >= mean).sum()) / (1 + len(ref))))

    original = compare(targets, draws(targets, 50000))
    if abs(original["gap"] - 1.64) > .10:
        raise SystemExit("Eight-object reproduction failed")
    return dict(false_positive=fp, power=power, original=original, included=six,
                restricted=compare(six, null), scores=values,
                pool_sizes={k: len(pools[v]) for k, v in strata.items()})


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
