"""Recalculate power for fixed counts of lengths 2, 3, 4, 5. Never reads signs."""
from pathlib import Path
import argparse
import json
import numpy as np


def conditional(summary, counts):
    if len(counts) != 4 or min(counts)<0 or not 1 <= sum(counts) <= 500:
        raise ValueError("Supply four nonnegative counts totalling 1 to 500")
    tails = []
    for table in summary["tables"]:
        pmf = np.array([1.0])
        for n, (size, hits) in zip(counts, table):
            p = hits/size
            for _ in range(n):
                pmf = np.convolve(pmf, [1-p,p])
        tails.append(np.r_[pmf[::-1].cumsum()[::-1], 0.0])
    k = int(np.flatnonzero(tails[0] <= .05)[0])
    floor = summary["floor"]
    qualifies = bool(floor and sum(counts) >= floor and not summary["provisional"]
                     and min(t[k] for t in tails[1:]) >= .8)
    return dict(n=sum(counts), critical=k, size=tails[0][k], core=tails[1][k],
                broad=tails[2][k], passes_numeric_gate_only=qualifies)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("counts", type=int, nargs=4)
    summary = json.loads(Path(__file__).with_name("results.json").read_text())
    print(json.dumps(conditional(summary, parser.parse_args().counts), indent=2))
