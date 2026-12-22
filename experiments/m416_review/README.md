# M-416 evidence check · 22 December 2026

**Independent reviewers should start with the [unmarked form](REVIEW.md).** This is a retrospective source audit. We had already seen the data and the group result.

## One claim

CISI M-416 is the round seal with a perforated boss recorded as HR 4393, Marshall no. 309.

We used the fields of Michael Grasa’s [published V6A output sheet](https://doi.org/10.5281/zenodo.21381835) for an internal preliminary check. No endorsement is implied. The packet consists of the register, classification key, descriptive text and index cited in the form. We did not inspect the physical seal or a new photograph of its back.

- **R1 human review** — pending. No reviewer has signed off.
- **R2 provisional AI assessment** — supported (green for this narrow documentary claim). On the scan of CISI I p. 368, M-416 is printed beside 1309, HR 4393 and NMI 114. Marshall II p. 404 puts HR 4393 on row 309 with type H. The adjacent rows have different identifiers and type B. Page 371 defines (h) as round with perforated boss. Page 375 names HR 4393 within that section and describes its bevelled edges. The key and description come from the same publication.
- **Comparison and final colour** — withheld. The AI assessment is locked at [dc83a474](https://github.com/HarshInvader/open-indus/blob/dc83a474/experiments/m416_review/README.md) before receipt of human comments. Preserve R1 independently, then compare both assessments on this same packet. Record disagreement and any new source separately. Any new assessment requires its own version. A conflicting field number, a different type on the original row or a catalogue correction would reopen the identification.

### Correction to the size

The scan reads 0.9 inches and a depth of four feet, zero inches. OCR retained a space, but the parser combined the size and the first depth digit into 0.94. At 25.4 mm per inch, 0.9 inches rounds to ICIT’s 22.9 mm. The agreement may reflect conversion of one source. The type and description establish the reported shape independently of this calculation. The parser correction covers only this inspected row. Other OCR dimensions require their own checks.

## Separate observations outside the verdict

ICIT 2912.1 and Mahadevan 1309 both record five signs, complete, right to left. The project’s mapping permits the first four correspondences, three of them with multiple possible labels. It lacks W324. Thus the old similarity of 0.80 reflects missing coverage. It does not by itself establish a disagreement.

| ICIT | W016 | W405 | W001 | W255 | W324 |
|---|---|---|---|---|---|
| Mahadevan | M109 | M169 | M97 | M51 | M182 |

**Competing predictions.** A consistent W324 to M182 correspondence predicts M182 in other aligned occurrences. A context-specific substitution permits a different label. In the [existing alignments](../consensus_corpus/out/seq_links.json), both other ICIT texts with W324 pair it with M182 (123.1 with 9071, 3487.1 with 1329). Both are algorithmic substitutions in imperfect alignments. This is exploratory evidence from two examples. A new independently linked, legible counterexample would defeat the universal rule. It says nothing about sound or meaning. No mapping was changed.

If M-416 alone drove the group effect, omitting it should eliminate the gap. The [existing analysis](../redteam_round_order/results.json), under loo_N1 → KN, gives +1.593 bits per sign after omission (p about 0.0002), against +1.64 for all eight home round seals. This is a sensitivity check on the original sample. No new group test was run. Neither the measurement nor the catalogue correction changes the order scores.

To reproduce the record checks run `python3 -I experiments/m416_review/check.py` from the repository root after building the local ICIT and M77 data. Supply the same [external mapping](https://github.com/shaunmortal/indus/blob/main/data/bridge_WM.json) as [the register linker](../old_registers/link.py) at `sources/shaunmortal_indus/data/bridge_WM.json` (SHA-256 `03fb618130b8ba4bef59237e514ad6b71120fb293a92bf4726e3c948f489c549`). Inspect the printed pages separately to verify the transcription.
