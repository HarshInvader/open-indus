# Sign lists and counting units

The existing robustness grid covers Wells' ICIT transcription and a limited Parpola-derived variant. The complete Parpola-to-Mahadevan concordance remains unavailable in the open sources checked. The STOP list rules out another headline sweep on the same data. [Existing robustness results](../experiments/signlist_robustness/RESULTS.md)

| Transcription or mapping | Observed sign labels | Records | Distinct sequences | Sign tokens across records | Sign tokens across distinct sequences |
|---|---:|---:|---:|---:|---:|
| Mahadevan | 417 | 3,445 | 2,270 | 13,372 | 10,005 |
| Wells / ICIT | 712 | 5,679 | 3,504 | 18,044 | 13,190 |
| Mahadevan with the limited Parpola-derived merge | 416 | 3,445 | 2,269 | 13,372 | 10,003 |

The counts use the distributed normalized JSONL files. Distinct sequences retain line and damage boundaries in their identity. Sign-token counts exclude those boundaries. The Parpola sample aligns 598 tokens from 150 seals and covers 108 Mahadevan signs. The grid applies one supported merge, M287 with M293, to M77. The 416 labels describe that recoding. Wells has its own corpus, including fragments and additional records. Its counts also reflect transcription and sampling differences. [Frozen mapping and coverage](../experiments/signlist_robustness/variants.json)

In the existing Wells grid, ticked fish are final in 29 of 48 distinct-sequence observations and 31 of 57 observations with copies retained. The corresponding token analysis misses its 0.05 bar. Copy-free left-to-right reversals are 19 of 23 in the distinct-sequence test (p = 0.0013 against its 0.001 bar). The separately specified token analysis passes. The independent six-then-fish analyses report 13 of 33 Wells slots, using the same corpus and largely overlapping physical objects with M77. [Robustness grid](../experiments/signlist_robustness/table.md) · [Six-then-fish replication](../experiments/s4_sixfish_rare_null/RESULTS.md)

The original robustness preregistration has a historical hash mismatch flagged in the project audit. These are descriptive references to the existing run. The inventory count, round seals and copper types were outside that grid. A later round-seal test found weaker order across 12 alternative lists. [Hash audit](prereg/HASHES_KNOWN_ISSUES.txt) · [Round-seal list test](../experiments/s8_round_signlists/RESULTS.md)

Recount from the repository root:

```python
import json
from pathlib import Path

variants = json.loads(Path("experiments/signlist_robustness/variants.json").read_text())
parpola = variants["partitions"]["parpola"]
for name, mapping in (("m77_texts", {}), ("icit_texts", {}), ("m77_texts", parpola)):
    with Path("data", name + ".jsonl").open() as stream:
        records = [tuple(mapping.get(s, s) for s in json.loads(line)["seq"]) for line in stream]
    distinct = set(records)
    def signs(sequences):
        return [s for row in sequences for s in row if s not in {"|", "#"}]
    print(name, bool(mapping), len(set(signs(records))), len(records), len(distinct),
          len(signs(records)), len(signs(distinct)))
```
