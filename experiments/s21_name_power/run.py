"""Planning only. Does not read any Indus seal texts."""
import csv
import json
import re
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from elamite_names.build import syllab

weights = np.array([9,7,5,1]) / 22


def inventory(path, reference=False):
    out = set()
    for row in csv.DictReader((HERE.parent / path).open()):
        if reference and (row["date"] != "Ur III" or row["language"] not in ("Sumerian","Akkadian")):
            continue
        raw = row["written"]
        if re.search(r"(?i)(?:^|[-.+|])x(?:$|[-.+|])", raw):
            continue
        units = tuple(syllab(raw).split("."))
        if 2 <= len(units) <= 5:
            out.add(units)
    return out


def counts(names):
    return [(len(group), sum(len(set(x)) < n for x in group))
            for n in range(2,6) for group in [[x for x in names if len(x)==n]]]


def rate(table, rng=None):
    sizes, hits = np.array(table).T
    if rng is not None:
        hits = rng.binomial(sizes, hits/sizes, size=(2000,4))
    return (hits/sizes) @ weights


def curve(rates):
    # Add one Bernoulli trial by convolution. Index n+1 is the never-reject case.
    pmfs = np.ones((len(rates),1))
    for n in range(1,501):
        pmfs = np.array([np.convolve(p, [1-r,r]) for p,r in zip(pmfs,rates)])
        tails = np.pad(pmfs[:,::-1].cumsum(axis=1)[:,::-1], ((0,0),(0,1)))
        k = int(np.flatnonzero(tails[0] <= .05)[0])
        yield n,k,*tails[:,k].tolist()


def main():
    ref = inventory("onomasticon/names.csv", True)
    core = inventory("elamite_names/short_Elamite_core.csv")
    broad = inventory("elamite_names/names_all.csv")
    overlap = ref & (core | broad)
    tables = [counts(x-overlap) for x in (ref,core,broad)]
    report = dict(overlap=len(overlap), tables=tables)
    if any(n==0 for t in tables for n,_ in t):
        return dict(report, stop="empty stratum")
    rates = [float(rate(t)) for t in tables]
    report["rates"] = rates
    if min(rates[1:]) <= rates[0]:
        return dict(report, stop="nonpositive contrast")
    results = list(curve(rates))
    with (HERE/"curve.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["n","critical","size","core","broad"])
        w.writerows(results)
    report["first"] = [next((row[0] for row in results if row[j]>=.8),None) for j in (3,4)]
    floor = max((row[0] for row in results if min(row[3:])<.8),default=0)+1
    report["floor"] = floor if floor<=500 else None
    rng = np.random.default_rng(2102)
    if floor<=500:
        critical = results[floor-1][1]
        report["simulation"] = [float(np.mean(rng.binomial(floor,p,20000)>=critical)) for p in rates]
    ref_boot = rate(tables[0],rng)
    report["intervals"] = [np.quantile(rate(t,rng)-ref_boot,[.025,.975]).tolist() for t in tables[1:]]
    report["provisional"] = any(lo<=0 for lo,_ in report["intervals"])
    return report


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
