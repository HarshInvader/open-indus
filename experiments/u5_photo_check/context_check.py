"""Recount the descriptive U5 edition check from the normalized corpora."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTER_LINKS = {
    "1323.2": (4450, 2),  # H-301, Vats seal 450
    "2329.1": (2620, 0),  # M-1822, Mackay seal 620
    "70.1": (6202, 0),    # C-70, CH 2848
    "71.1": (6124, 0),    # C-53, CH 3051
    "72.1": (6113, 0),    # C-76, CH 3148
}


def corpus(name):
    with (ROOT / "data" / f"{name}.jsonl").open() as stream:
        return [json.loads(line) for line in stream]


def main():
    icit = corpus("icit_texts")
    m77 = {(r["text_no"], r["side"]): r["seq"] for r in corpus("m77_texts")}
    for pair in (["W032", "W031"], ["W031", "W032"]):
        records = []
        for row in icit:
            seq = row["seq"]
            for i in range(len(seq) - 1):
                if seq[i:i + 2] == pair:
                    records.append((row, i))
        print(*pair, {
            "records": len({row["id"] for row, _ in records}),
            "distinct_sequences": len({tuple(row["seq"]) for row, _ in records}),
            "text_final": sum(i + 2 == len(row["seq"]) for row, i in records),
            "run_final": sum(row["seq"][i + 2:i + 3] in ([], ["|"], ["#"]) for row, i in records),
            "after_W171": sum(i > 0 and row["seq"][i - 1] == "W171" for row, i in records),
        })
        for row, _ in records:
            if row["id"] in REGISTER_LINKS:
                link = REGISTER_LINKS[row["id"]]
                reading = m77[link]
                print(row["cisi"], ".".join(map(str, link)),
                      {mark: reading.count(mark) for mark in ("M93", "M94")})


if __name__ == "__main__":
    main()
