"""S6 seed sweep: run experiments/ledger/v2_reruns.py + build_ledger.py under many seeds, in scratch copies.

Run from the repo root (needs data/ and sources/ from `python3 datasets/fetch.py corpus`):

    .venv/bin/python -I experiments/s6_q_determinism/sweep.py RUN [--jobs 1]

Each run: v2_reruns.py, then build_ledger.py, then the lr_* p-values are written into a copy of the
COMMITTED docs/test_ledger.csv (see patch_committed_ledger), then merge_rows.py appends pending experiment
rows and recomputes every q column. That q is the one README would cite. The q from build_ledger.py's own
(smaller) rebuilt ledger is kept as `ledger_build_only`.

RUN is one of
    A   unmodified v2_reruns.py (as of commit 1c1da07), PYTHONHASHSEED = 0..19
    B   S6 v2_reruns.py (300 lexicon permutations), master seed fixed, PYTHONHASHSEED = 0, 1, 2   (determinism check)
    C   S6 v2_reruns.py (300 lexicon permutations), INDUS_SEED = 1..20, each with PYTHONHASHSEED = its seed + 100
    D   as C, run after the S6b change (10,000 lexicon permutations); docs/prereg/s6b_lexicon_null.md

The archival runs use the original ledger, pending rows and tracked inputs from BASE_COMMIT.
With --current-ledger, the correction instead uses the checkout's ledger and pending rows.
Use --out-dir for current-ledger or single-seed runs so their results stay separate.

Each run gets its own scratch directory: experiments/ledger and docs/ are copied (they are written),
everything else is symlinked, so nothing in the repository is overwritten. Scripts run with `-s -P`, not
`-I`: `-I` implies `-E`, under which Python ignores PYTHONHASHSEED. Results go to
experiments/s6_q_determinism/runs/<RUN>/<tag>/ (v2_reruns.json, the ledger rows we need, a log;
not committed, git-ignored) and the aggregate for each run to runs/<RUN>.json (committed).
"""
import argparse, csv, hashlib, json, os, shutil, subprocess, sys, tarfile, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PY = sys.executable
BASE_COMMIT = "1c1da07ca4a23360c3ca753ce77786254a6f602b"
S6_COMMIT = "833f362a291b1c0c7d993e32458321b06ea36c12"
S6B_COMMIT = "c375a032a74a08b855802e2a4eccc98f6d92d0fb"
KEEP = ["lr_gulf", "rt_gulf"]  # rows whose q we report; all lr_* p-values are kept too


def snapshot(root, run):
    """Extract the original tracked inputs and select the code used for this sweep."""
    with tempfile.TemporaryFile() as archive:
        subprocess.run(["git", "archive", BASE_COMMIT], cwd=ROOT, stdout=archive, check=True)
        archive.seek(0)
        with tarfile.open(fileobj=archive) as tree:
            tree.extractall(root, filter="data")

    for name in ("data", "sources"):
        (root / name).symlink_to(ROOT / name, target_is_directory=True)
    code = S6B_COMMIT if run == "D" else S6_COMMIT
    paths = ["experiments/ledger/build_ledger.py"]
    if run != "A":
        paths.append("experiments/ledger/v2_reruns.py")
    for path in paths:
        source = subprocess.check_output(["git", "show", f"{code}:{path}"], cwd=ROOT)
        (root / path).write_bytes(source)


def scratch(w, source, current_ledger):
    for p in source.iterdir():
        if p.name not in ("experiments", "docs"):
            (w / p.name).symlink_to(p)
    shutil.copytree(source / "docs", w / "docs", symlinks=True)
    (w / "experiments").mkdir()
    for p in (source / "experiments").iterdir():
        target = w / "experiments" / p.name
        if p.name == "ledger":
            shutil.copytree(p, target)
        elif current_ledger and p.is_dir():
            target.mkdir()
            for child in p.iterdir():
                if child.name != "ledger_rows.csv":
                    (target / child.name).symlink_to(child)
        else:
            target.symlink_to(p)
    if current_ledger:
        for p in ROOT.glob("experiments/*/ledger_rows.csv"):
            target = w / p.relative_to(ROOT)
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(p, target)


def ledger_rows(w):
    rows = {r["id"]: r for r in csv.DictReader(open(w / "docs" / "test_ledger.csv"))}
    return {k: {c: rows[k][c] for c in ("p_value", "q_global", "q_area", "q_hier", "q_all")}
            for k in rows if k in KEEP or k.startswith("lr_")}


def patch_committed_ledger(w, ledger):
    """build_ledger.py rebuilds the ledger from its own rows only; ~500 committed rows have no script behind
    them, so a rebuilt ledger is smaller than the real one and its q-values are too low. Instead, take the
    COMMITTED docs/test_ledger.csv and replace only the p_value (and note) of the rows this run recomputed
    (every lr_* row). merge_rows.py then adds pending experiment rows and recomputes every q column."""
    new = {r["id"]: r for r in csv.DictReader(open(w / "docs" / "test_ledger.csv")) if r["id"].startswith("lr_")}
    rows = list(csv.DictReader(open(ledger, newline="")))
    cols = list(rows[0].keys())
    for r in rows:
        if r["id"] in new:
            r["p_value"] = new[r["id"]]["p_value"]; r["note"] = new[r["id"]]["note"]
    with open(w / "docs" / "test_ledger.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=cols); wr.writeheader(); wr.writerows(rows)


def one(run, tag, source, out_dir, current_ledger, env_extra):
    out = out_dir / run / tag
    out.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    env.update(env_extra)
    t0 = time.time()
    ledger = (ROOT if current_ledger else source) / "docs" / "test_ledger.csv"
    with tempfile.TemporaryDirectory(prefix="s6_", dir=os.environ.get("S6_SCRATCH")) as tmp:
        w = Path(tmp)
        scratch(w, source, current_ledger)
        with (out / "log.txt").open("w") as log:
            for script in ("v2_reruns.py", "build_ledger.py", "merge_rows.py"):
                # -I ignores PYTHONHASHSEED. -s -P still exclude user site and the script directory.
                process = subprocess.run([PY, "-s", "-P", f"experiments/ledger/{script}"],
                                         cwd=w, env=env, stdout=log, stderr=subprocess.STDOUT)
                if process.returncode:
                    raise RuntimeError(f"{run}/{tag}: {script} failed, see {out / 'log.txt'}")
                if script == "build_ledger.py":
                    built = ledger_rows(w)
                    patch_committed_ledger(w, ledger)
        keep = ledger_rows(w)
        shutil.copy(w / "experiments" / "ledger" / "v2_reruns.json", out / "v2_reruns.json")
    raw = (out / "v2_reruns.json").read_bytes()
    summ = dict(run=run, tag=tag, env=env_extra, seconds=round(time.time() - t0),
                v2_reruns_sha256=hashlib.sha256(raw).hexdigest(), F=json.loads(raw)["F_gulf_round"],
                ledger=keep, ledger_build_only=built)
    (out / "summary.json").write_text(json.dumps(summ, indent=1))
    print(f"{run}/{tag}: {summ['seconds']} s, lr_gulf p={keep['lr_gulf']['p_value']} "
          f"q_all={keep['lr_gulf']['q_all']}", flush=True)
    return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", choices=["A", "B", "C", "D"])
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--seed", type=int, help="run a single seed from the selected sweep")
    ap.add_argument("--current-ledger", action="store_true", help="use this checkout's ledger and pending rows")
    ap.add_argument("--out-dir", type=Path, help="output directory for a separate rerun")
    a = ap.parse_args()
    if (a.current_ledger or a.seed is not None) and a.out_dir is None:
        ap.error("--out-dir is required for --current-ledger or --seed")
    out_dir = a.out_dir or HERE / "runs"

    if a.run in ("A", "B"):
        seeds = range(20) if a.run == "A" else range(3)
        plan = [(h, f"hash{h:02d}", dict(PYTHONHASHSEED=str(h))) for h in seeds]
    else:
        plan = [(s, f"seed{s:02d}", dict(INDUS_SEED=str(s), PYTHONHASHSEED=str(s + 100))) for s in range(1, 21)]
    if a.seed is not None:
        plan = [item for item in plan if item[0] == a.seed]
        if not plan:
            ap.error("--seed is outside the selected sweep")

    with tempfile.TemporaryDirectory(prefix="s6_source_", dir=os.environ.get("S6_SCRATCH")) as tmp:
        source = Path(tmp)
        snapshot(source, a.run)
        with ThreadPoolExecutor(a.jobs) as pool:
            results = list(pool.map(lambda item: one(a.run, item[1], source, out_dir, a.current_ledger, item[2]), plan))
    (out_dir / f"{a.run}.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
