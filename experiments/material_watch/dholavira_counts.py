"""Check Dholavira count fields without guessing where to split any sign."""
import csv
from pathlib import Path
import re
import sys

default = Path(__file__).resolve().parents[2] / "sources/field-cady_indus_valley_script_corpus/inscriptions.csv"
with (Path(sys.argv[1]) if len(sys.argv) > 1 else default).open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
site = [r for r in rows if r["site"] == "Dholavira"]
plain = [r for r in site if re.fullmatch(r"\+[0-9]{3}(-[0-9]{3})*\+", r["text"])
         and "000" not in r["text"]]
print("Dholavira rows", len(site), "eligible", len(plain))
for r in plain:
    n = str(r["text"].count("-") + 1)
    if any(r[k] != n for k in ("signs", "text length")):
        print(r["id"], r["text"], n, "codes vs length", r["text length"], "signs", r["signs"])
print("547 across export", [r["id"] for r in rows if re.search(r"(?<![0-9])547(?![0-9])", r["text"])])
for grid in ("35 x 34 x 2", "47 x 78 x 3"):
    for r in site:
        if r["block-house"].rstrip("- ") == grid:
            print(grid, r["id"], r["excavation-idno"], r["depth"], r["material"],
                  r["horizontal(mm)"], r["vertical(mm)"], r["symbol"])
