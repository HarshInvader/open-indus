"""Partial displacement controls on matched square seals using S8 folds and scoring."""
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from s8_round_signlists import run as s8


def move(seq, dose, rng):
    x = dose * len(seq)
    lo = 0 if x < 2 else int(x)
    hi = 2 if x < 2 else lo + 1
    k = hi if rng.random() < (x-lo)/(hi-lo) else lo
    if not k:
        return seq
    assert 2 <= k <= len(seq)
    idx = rng.permutation(len(seq))[:k]
    out = list(seq)
    for j, pos in enumerate(idx):
        out[pos] = seq[idx[j-1]]
    assert sorted(out) == sorted(seq)
    return tuple(out)


def design(name):
    relabel = s8.relabel_fn(name)
    texts = [tuple(relabel(i, t)) for i, t in enumerate(s8.NT0)]
    square = {t["id"] for t in s8.icit_texts() if t["type"] == "SEAL:S"}
    prior = json.loads((HERE.parent / "s8_round_signlists/results.json").read_text())
    eight = prior["variants"][name]["home_round_ids"]
    six = json.loads((HERE.parent / "s1_shape/results.json").read_text())["included"]
    models, counts = [], []
    for f in range(10):
        train = [t for i,t in enumerate(texts) if s8.F10[i] != f]
        models.append(s8.Q.KN(train))
        counts.append(Counter(x for t in train for x in t))

    def key(i):
        return len(texts[i]), sum(counts[s8.F10[i]][x] < 10 for x in texts[i])

    pools = defaultdict(list)
    for i, ident in enumerate(s8.IDS):
        if ident in square and len(set(texts[i])) > 1:
            length, rare = key(i)
            pools[min(9,length), min(3,rare)].append(i)
    assert len(eight) == 8 and len(six) == 6 and set(six) <= set(eight)
    slots = {ident: s8.key_for(*key(list(s8.IDS).index(ident)), pools) for ident in eight}

    @lru_cache(None)
    def baseline(i):
        alt = s8.perms(texts[i], s8.g("perm", name, i))
        return np.mean([models[s8.F10[i]].bits(t) for t in alt])

    @lru_cache(80000)
    def score(i, seq):
        return models[s8.F10[i]].bits(seq) - baseline(i)

    def group(ids):
        rng = s8.g("S16", name, len(ids), "reference")
        costs = []
        for ident in ids:
            pool = pools[slots[ident]]
            intact = [score(i, texts[i]) for i in pool]
            costs.append(rng.choice(intact, 50000))
        critical = np.quantile(np.mean(costs, axis=0), .95)

        def simulate(percent):
            rng = s8.g("S16", name, len(ids), percent)
            changed = total = 0
            sums = np.zeros(5000)
            for ident in ids:
                for j, i in enumerate(rng.choice(pools[slots[ident]], len(sums))):
                    orig = texts[i]
                    seq = move(orig, percent/100, rng)
                    sums[j] += score(i, seq)
                    changed += sum(a != b for a,b in zip(seq,orig))
                    total += len(seq)
            return dict(selected=percent, changed=round(changed/total,5),
                        detected=float(np.mean(sums/len(ids) > critical)))

        intact, full = simulate(0), simulate(100)
        if intact["detected"] > .065 or full["detected"] < .80:
            raise SystemExit(f"Failed {name} {len(ids)} {intact} {full}")
        return dict(ids=ids, cutoff=float(critical), pools=[len(pools[slots[x]]) for x in ids],
                    curve=[intact]+[simulate(p) for p in (10,25,50,75)]+[full])

    return {str(len(ids)):group(ids) for ids in (eight,six)}


if __name__ == "__main__":
    results = {name:design(name) for name in ("ICIT","M77","parpola")}
    print(json.dumps(results, indent=2))
