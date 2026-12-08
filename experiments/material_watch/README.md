# Material watch

Watches open sources for the new primary material that would reopen a route closed in `docs/EXPERT_GATES.md`. Not a test; a hit is a lead to open and check against the route's gate.

- Run: `python3 -I experiments/material_watch/watch.py` (network only, about 5 minutes at one request per second). Intended cadence: weekly.
- Checks: CDLI artifacts whose transliteration contains me-luh-ha (record fields, seals, impressions); the two requested tablets P453801 and P516366, including whether CDLI now serves a photo; Zenodo records for Indus-script terms.
- Photo check validated against a known case: YBC 5447 (P306518) returns a photo, P453801 does not. It runs as a positive control on every pass.
- Baseline 2026-11-26: 184 Meluhha artifacts, 59 Zenodo records; neither requested tablet has a photo or a transliterated impression on CDLI.
- Outputs: `snapshots/<date>.json`, `reports/<date>.md`.

## Evidence triggers

As of 2026-12-08, the research queue runs on new evidence. Use the existing watch reports and public releases as signals. Recheck a route when its input changes.

| Signal | Action |
| --- | --- |
| CISI 3.1 pp. 423–441 or an equivalent HARP accession concordance becomes accessible | Resolve H90-1687/3103-1 and H90-1576/3011-17 by field number. Confirm inscription status before preparing any blind reading. [Concordance](../harappa_concordance/RESULTS.md) |
| Accessible MFA Chanhu-daro catalogue photographs or sharper Mohenjo-daro images arrive | First run the accession recall or image resolution check. Reopen U5 only when its image and blind coverage requirements can be met. [MFA gate](../harappa_concordance/CHECK.md) · [U5 rule](../../docs/prereg/u5_photo_check.md) |
| CDLI or Zenodo reports a changed artifact or release, or HARP or another publisher releases primary material | Verify the objects and compare the new coverage with the [expert gates](../../docs/EXPERT_GATES.md). Score only once a [frozen forward trigger and its prediction-specific minimum](../../docs/prereg/forward_predictions.md) are met. |
