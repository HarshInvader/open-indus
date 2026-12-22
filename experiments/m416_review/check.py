"""Recheck the M-416 transcription links. No fitting or new hypothesis test."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
exp = root / "experiments"


def one(rows, **fields):
    match, = (r for r in rows if all(r[k] == v for k, v in fields.items()))
    return match


def register(name, **fields):
    with (exp / "old_registers" / name).open(newline="") as f:
        return one(csv.DictReader(f), **fields)


def records(name):
    with (root / "data" / name).open() as f:
        return list(map(json.loads, f))


with (exp / "register_review/links.csv").open(newline="") as f:
    index = one(csv.DictReader(f), proposed="M-416")
row = register("mic_seals.csv", field_no=index["field"])
linked = register("registers.csv", field_no=index["field"], cisi=index["proposed"])
assert index["field"] == "HR 4393" and row["serial"] == "309"
assert row["l_in"] == linked["l_in"] == "0.9" and row["level_ft"] == "-4.00"
texts = records("icit_texts.jsonl")
w = one(texts, cisi=index["proposed"])
m = one(records("m77_lines.jsonl"), text_no=int(index["m77"]))
assert w["id"] == linked["icit_ids"] == "2912.1" and m["text_no"] == 1309
assert w["complete"] and m["complete"] and (w["direction"], m["direction"]) == ("R/L", "right-to-left")
assert round(float(row["l_in"]) * 25.4, 1) == float(w["width_mm"])
print("HR 4393 / 309 / M-416 / 1309 / 2912.1, 0.9 in rounds to 22.9 mm")

bridge = json.loads((root / "sources/shaunmortal_indus/data/bridge_WM.json").read_text())
assert len(w["seq"]) == len(m["signs"]) == 5
for ws, ms in zip(w["seq"], m["signs"]):
    allowed = bridge.get(str(int(ws[1:])), {}).get("M", [])
    if ws == "W324":
        assert not allowed and ms == "M182"
    else:
        assert int(ms[1:]) in allowed
    print(ws, ms, allowed or "unmapped")

links = json.loads((exp / "consensus_corpus/out/seq_links.json").read_text())
others = {t["id"] for t in texts if "W324" in t["seq"] and t["id"] != w["id"]}
assert others == {"123.1", "3487.1"}
for ident in sorted(others):
    key, = (k for k, v in links.items() if v["icit"] == ident)
    pairs = [op[1] for op in links[key]["ops"] if op[2] == "W324"]
    print(ident, key, pairs)
    assert pairs == ["M182"]
results = json.loads((exp / "redteam_round_order/results.json").read_text())
print("Prior KN sensitivity", one(results["loo_N1"]["KN"]["rows"], dropped=w["id"]))
