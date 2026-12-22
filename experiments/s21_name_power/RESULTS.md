# S21 · How many verified round texts would a repetition test need?

**Plan for at least 54 independent usable texts under the assumed length mix. The real test stays closed.** The 54 catalogue objects abroad include other shapes, damaged texts and uncertain readings. They cannot be counted as 54 usable texts. The older [22% power result](../round_name_shape/RESULTS.md) tested a different rule.

This test asks whether at least one written unit repeats in a name. A one-to-one spelling preserves repeats. Multiple spellings per syllable, logograms, affixes and non-name inscriptions can all break that assumption. A result could distinguish these proxy inventories under this model. It could not identify a language or a person.

## Calibration

[Plan](../../docs/prereg/s16_s21_parallel.md) · [Inputs and diagnostics](results.json) · [All 500 sample sizes](curve.csv)

We removed 20 shared sequences. Each cell shows spellings with a repeat over distinct spellings. All inventories use the same mechanical segmentation. An eastern place label need not indicate an eastern language.

| Inventory | 2 units | 3 | 4 | 5 | Rate at 9:7:5:1 length mix |
|---|---:|---:|---:|---:|---:|
| Ur III reference | 3/148 | 29/409 | 28/268 | 3/73 | 5.65% |
| Eastern core | 0/1 | 8/28 | 3/13 | 1/2 | 16.61% |
| Eastern broad | 0/4 | 12/38 | 3/14 | 1/2 | 17.19% |

Exact binomial power first reaches 80% at 47 for core and 45 for broad. The cutoff changes in whole counts, causing dips. At 53, core power is 79.91%. From 54 through 500 both stay above 80%. With 54 random lengths the critical count is seven repeats, size 3.16%, power 81.48% and 84.28%. A separate 20,000-draw check gave 3.01%, 82.04% and 84.37%.

The type bootstrap gives 95% intervals of +3.0 to +19.5 and +3.8 to +19.2 percentage points for the two contrasts. **The core has only one two-unit name.** Resampling it cannot represent uncertainty about unseen types. The 54 figure is a model-based planning floor, with especially poor evidence for short names. More short reference names are a priority.

## Rule before opening sign outcomes

Require S18 to verify at least 54 distinct round texts, one per object, two readers agreeing on undamaged readings and direction. Use the [original residue exclusions](../../docs/prereg/round_name_shape.md) and retain lengths 2–5. Freeze the actual lengths first. Require size ≤5% and both powers ≥80% conditional on these lengths. The historical mix of 9, 7, 5 and 1 yields only 22 usable lengths before verification. At those lengths simulated-model power is 52% and 55%. No actual repeat outcomes were read.

Run `nice -n 20 .venv/bin/python -I experiments/s21_name_power/run.py` for the curve and JSON summary. Run `.venv/bin/python -I experiments/s21_name_power/check_lengths.py 9 7 5 1` for the length check. The four arguments are counts for lengths 2 through 5. A numeric pass cannot certify source quality.
