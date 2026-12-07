# U5 photo check

**Inconclusive.** The blind reader could not isolate the target mark on either of the two Mohenjo-daro seals for which we located photos. The mirror and different-layout controls were identified correctly. The photos do not justify treating the reversed Wells pair as the Chanhu-daro end mark.

| Object | Photo | Blind crop | Observation |
|---|---|---|---|
| M-169 (2694.1) | CISI 1, PDF p. 86, impression a | Q6 | Faint verticals and a possible joining top bar. It is unclear which lines are cut strokes. |
| M-326 (2844.3) | CISI 1, PDF p. 118, impression c | Q3 | Two short dashes, with a higher diagonal and a clipped angular form whose boundary is uncertain. |
| M-1822 (2329.1) | Photo unlocated in the two local CISI volumes | — | No rating. |
| C-53 (71.1, CH 3051) | Mackay, plate LI.24, orientation unconfirmed | Q4 | Three separate strokes of similar height on a common baseline. Two verticals share a narrow gap, and the third stroke slants across a wider gap. |
| C-70 (70.1, CH 2848) | Mackay, plate LII.2, orientation unconfirmed | Q1 | Visible diagonals and verticals. The boundary between the mark and nearby strokes is unclear. |
| C-76 (72.1, CH 3148) | Mackay, plate LI.13, orientation unconfirmed | Q8 | A long near-vertical and a shorter detached diagonal in the isolated crop. Edge fragments prevent a claim about the full original mark. |
| Controls | Horizontal reflection of C-53 and neighboring two-tier strokes from M-169 | Q2, Q7 | Q2 matched Q4 after reflection. Q7's lower row was distinguished from the C-53 group by spacing and slant. |

The sources cover only two of the three Mohenjo-daro targets and neither target could be rated confidently. The blind reader saw anonymous crops and recorded stroke geometry before the source key was opened. Photographic compatibility would concern graphic form only. The existing concentration of the transcribed M93 at Chanhu-daro remains a finding about edition labels. Whole-mark, two-numeral and reading-direction interpretations remain unresolved.

## Reconstructing the packet

Read the native CISI page images `v1-086-085.jpg` and `v1-118-117.jpg` from the carver-hands extraction. For M-169 extract (540, 330, 760, 537) and enlarge 3×, then crop Q6 (513, 0, 655, 172) and Q7 (249, 33, 389, 192). For M-326 extract (275, 720, 784, 945) and enlarge 3×, then crop Q3 (395, 405, 560, 520). In the NUFJ Mackay scans, use leaves 0419 and 0420. Extract C-53 (1425, 1408, 1805, 1615), C-76 (656, 950, 985, 1140) and C-70 (534, 322, 722, 471) respectively. Enlarge 2× and crop Q4 (20, 269, 132, 371), Q8 (35, 180, 152, 319) and Q1 (192, 116, 310, 223). Q2 reflects Q4 across its vertical axis. Coordinates are left, top, right, bottom in pixels. No plate images are redistributed. [CISI volume 1](https://rarebooksocietyofindia.org/book_archive/CorpusVol1.pdf) · [Mackay excavation plates](https://archive.org/details/nufj-chanhu-daro-excavations-1935-36-by-ernest-j-h-mack)

## Descriptive follow-up: context and object links

The two pair orders occupy different positions in ICIT. In the reversed order, seven of nine records have the pair directly after W171. In the Chanhu-daro order, eight of ten have the pair at the end of the whole text. A pair at a line end or before a break counts as run-final. These are descriptive observations on seen data.

| Order | ICIT records | Distinct sequences | Text-final | Run-final | After W171 |
|---|---:|---:|---:|---:|---:|
| W032 W031 | 9 | 7 | 1 | 2 | 7 |
| W031 W032 | 10 | 9 | 8 | 9 | 0 |

Five exact-object links can be checked through excavation identifiers without relying on sign similarity. The reversed cases M-1822 (DK 6267, Mackay 1938 register 620) and H-301 (Vats register 450) have a single M94 in Mahadevan's corresponding reading. The Chanhu-daro cases C-53, C-70 and C-76 have a single M93. The other proposed links need independent object confirmation. The editors distinguish two recorded forms on these examples. Two exact reversed links are too few to make a general claim about the mark, and both editions can describe related graphic variants differently. [Object register](../old_registers/registers.csv) · [Recount](context_check.py)

**Photo located after the blind check.** The same register links M-1822 to impression 620 on plate XCVIII of Mackay's excavation report. Archive leaf 209 shows the numbered impression. The native archive JP2 is 4,766 × 6,827 pixels (SHA-256 `473cf2528389a51ee4773e43323911ada7812caadc2bb3a9d945f14d992ca705`). This is an exact-source lead for a future blind packet. It was outside the original packet. The two available CISI volume 1 downloads are byte-identical. Their target pages are about 811 × 1,150 pixels, giving roughly eight image pixels per millimetre across the relevant 26.7 mm seals. This clears neither the follow-up's 10 px/mm recovery gate nor the original coverage requirement with two confidently legible targets. [Mackay plate XCVIII](https://archive.org/details/in.gov.ignca.9954/page/n209)

A title search of Internet Archive found the two relevant CISI uploads. Their original PDF SHA-1 values match the local files for both volumes. Their JP2 archives are derivatives from those PDFs. This search yielded no new scan. [Archive volume 1](https://archive.org/details/corpus-vol-2) · [Archive volume 2](https://archive.org/details/corpus-vol-2_202409)

### Mackay plate resolution

**M-326 also has a published impression. Both Mackay targets fall below the recovery gate.** The CISI register gives DK 4161 for M-326. Mackay's register gives that field number for no. 405, and plate XCIV prints the numbered group. No. 407 on the same plate matches the locator in the independent plate audit. [CISI register extraction](../old_registers/parse_cisi.py) · [Mackay register](../old_registers/fem_seals.csv) · [Plate XCIV](https://archive.org/details/in.gov.ignca.9954/page/n201)

The graded source check used the original JP2s and the [existing enlargement detector](../plate_corpus/v2_effres.py). Crop boxes are native pixel coordinates, left, top, right, bottom. The detector finds sixfold pixel replication on both exact crops, in line with the earlier plate audit. The approximate crop sizes and published object dimensions yield the following estimates.

| Object | Mackay no. | Archive leaf | Crop | Size in mm | Nominal px/mm | Effective px/mm |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| M-326 | 405 | 201 | 1246, 3970, 1762, 4487 | 26.67 × 26.67 | 19.37 | 3.23 |
| M-1822 | 620 | 209 | 2726, 3796, 3174, 4287 | 21.59 × 21.84 | 21.60 | 3.60 |

Leaf 201 JP2 SHA-256: `55d344c86921ed06929751a7fee0e844451fc3f75743a1e888ca4471d083f054`. The [sealed source check](PLATE_SOURCE_CHECK.md) has SHA-256 `c656c0adafda9ac9257230b18c557a3afab4cec5f239d90c4b0e0af4d471220e`. Both estimates are under the 10 effective px/mm recovery gate. The plate labels were inspected for provenance. No new glyph ratings were made. The exact-object identifiers for a different source are DK 4161 (M-326), DK 6267 (M-1822) and DK 962 (M-169). [Plate XCVIII](https://archive.org/details/in.gov.ignca.9954/page/n209) · [Prior scan audit](../plate_corpus/RESULTS_v2.md)
