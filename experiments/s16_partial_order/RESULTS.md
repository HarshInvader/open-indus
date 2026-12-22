# S16 · How much disruption can the order test detect?

**Moving half the positions was the first tested level detected reliably.** At one quarter the test missed roughly four cases in ten. A negative result on a subtle difference is weak evidence.

Detection rates in 5,000 planted groups per cell, relative to the 95th percentile of 50,000 intact matched groups. Columns indicate the fraction of positions selected in expectation. A repeated sign can mask a move.

| Mapping | Group size | Intact | 10% | 25% | 50% | 75% | 100% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wells | 8 | 4.80% | 19.70% | 60.12% | 98.58% | 99.94% | 100% |
| M77 bridge | 8 | 4.62% | 19.26% | 58.04% | 97.36% | 99.84% | 100% |
| Parpola mapping | 8 | 5.22% | 19.34% | 57.06% | 97.24% | 99.76% | 100% |
| Wells | 6 | 4.48% | 20.78% | 62.78% | 98.40% | 99.92% | 100% |
| M77 bridge | 6 | 5.20% | 21.48% | 61.26% | 97.94% | 99.86% | 100% |
| Parpola mapping | 6 | 4.56% | 19.98% | 61.08% | 97.70% | 99.88% | 100% |

The eight and six slots reproduce the length and rarity profiles of [S8](../s8_round_signlists/RESULTS.md) and the [S1 subset](../s1_shape/RESULTS.md). We drew only square seals for the controls. The smaller design has a different mix of lengths and rare signs. Its higher rates in some cells do not mean that fewer objects help. All three mappings use the same objects.

We randomly rotate selected positions within each text, preserving its inventory. Very short texts sometimes stay untouched and sometimes have two positions exchanged. Actual changed fractions were 9.7–10.0%, 24.8–25.0% and 49.8–49.9% at the first three levels. Simulation standard error is at most 0.71 percentage points per cell conditional on the cutoff. These rates describe the method under this experiment. They cannot tell us what proportion of signs ancient writers displaced or which language they used.

[Sealed design](../../docs/prereg/s16_s21_parallel.md) · [Raw rates and pools](results.json). With the S8 inputs installed, run `nice -n 20 .venv/bin/python -I experiments/s16_partial_order/run.py` from the repository root. Output is JSON on stdout.
