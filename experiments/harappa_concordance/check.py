"""Match the report's printed Harappa excavation numbers to the complete ICIT export."""

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ACCESSION = re.compile(r"(?<![A-Z0-9])H\s*(?:19)?(\d{2})\s*[-–— ]\s*(\d+)", re.I)


def field_numbers(value):
    return {f"H{year}-{serial}" for year, serial in ACCESSION.findall(value)}


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Field Cady inscriptions.csv")
    args = parser.parse_args()

    assert field_numbers("h 90–1575Figure 13.53 (a)") == {"H90-1575"}
    assert "H90-1575" not in field_numbers("H90-15750Figure 13.53 (a)")

    snapshot = set()
    with (ROOT / "data/icit_texts.jsonl").open() as stream:
        for line in stream:
            row = json.loads(line)
            snapshot.add((row["id"], row["cisi"]))

    index = defaultdict(set)
    export = read_rows(args.export)
    for row in export:
        if row["site"].strip().casefold() != "harappa":
            continue
        for number in field_numbers(row["excavation-idno"]):
            index[number].add((row["id"], row["cisi"]))

    report = read_rows(ROOT / "experiments/harappa_report_check/objects.csv")
    output = []
    for row in report:
        if not row["artifact_number"]:
            continue
        number, = field_numbers(row["artifact_number"])
        hits = sorted(index[number])
        cisi = sorted({cisi for _, cisi in hits if cisi and cisi != "-"})
        committed = [identifier for identifier, label in hits if (identifier, label) in snapshot]
        known = len(cisi) == 1 and bool(committed)
        previous = row["local_cisi_match"]
        if previous:
            assert known and cisi == [previous], (number, previous, hits)
        output.append({
            "figure": row["figure"], "field_number": number,
            "previous_match": previous, "cisi_matches": ";".join(cisi),
            "icit_ids_in_export": ";".join(identifier for identifier, _ in hits),
            "icit_ids_in_snapshot": ";".join(committed),
            "disposition": "in ICIT" if known else "unresolved",
        })

    assert len(output) == 27 and sum(bool(row["previous_match"]) for row in output) == 5
    writer = csv.DictWriter(sys.stdout, fieldnames=output[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(output)


if __name__ == "__main__":
    main()
