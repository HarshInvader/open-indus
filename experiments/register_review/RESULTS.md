# Checking the excavation register against the printed catalogues

**Nine object links need repair and four blanks can be filled.** The [object overlay](object_overlay.csv) gives the replacement identifiers. Join on source, serial, field and M77 together. Keep the original register for reproducing old runs. The ICIT IDs list available sides, without assigning them to M77 faces. No sign was reinterpreted.

For example, the OCR register gave Vats 595 the number H-303. CISI II p. 443 lists H-703, 3595, field 4765, HM 399. CISI I (scan leaf 406) puts H-303 with 3444 and field 11291. ICIT records 1608 and 1325 distinguish those finds by area, colour and depth as well. One side of the **wrong** pair had zero sign edits. Checking only disagreements would miss it. Seven repairs were independently read twice from the same scans. H-854 and H-986 have one reading and matching excavation metadata. All repairs remain open to review.

## How to contribute

1. Choose a candidate or conflict from [links.csv](links.csv). Check [reviewed.csv](reviewed.csv) first. Work from the excavation report and CISI Basic Data. Record the field and serial before comparing the proposed number. Do not use sign similarity.
2. Supply the edition, printed page, row, both numbers and any contradictory details. Leave doubtful digits unresolved. Do not upload restricted photos.
3. Check [faces.csv](faces.csv) for previously selected sides. The 562 archived comparisons include 93 excluded by the original distance cut. Of the 469 retained comparisons there are 415 M77 numbers and 458 ICIT side IDs. Eleven side IDs repeat. A zero in edits can coexist with unmapped signs. The old 250 edits per 1,931 compared tokens describe a selected sample, not the error rate of either edition. The old procedure chose the closest available side by sign distance. No corrected rate is claimed here.

## Scope and checks

The [rule](CHECK.md) was hashed after exploratory counts and before the depth and sample checks. Run `nice -n 20 python3 -I experiments/register_review/build.py` from the root with the [Field Cady export](https://github.com/field-cady/indus_valley_script_corpus) in the path specified in the script. The builder checks its digest, four controls, and the archived operation totals. The metadata join found 663 previously unlinked M77 numbers in this register (305 Vats, 293 Mackay and 65 Marshall), seven blank rows with another link, 359 listed links and 44 conflicts. These are links to known material. This count uses the register's M77 column and normalized identifiers. It supersedes an informal 660 estimate. A unique concatenated key can still be wrong.

Of the twelve sampled candidates, four had legible matching field and serial, four were unclear, three lacked an available index entry and H-176 appeared to say 11456 against 11466. The review was blind to sign content but the proposed IDs were visible. H-9 was already known from a previous study. The seven initial conflicts were deliberately selected, not sampled. No success rate is extrapolated. Scan leaves use zero-based local ind/pak image numbers.

For Vats, 254 of 280 usable depths agreed within half a foot versus 18 after shifting by one (25 unavailable). For Mackay, 193 of 223 agreed versus 182 shifted (70 unavailable). Mackay sorted by depth, so nearby rows often pass even for the wrong object. Do not use depth alone. The next useful work is second readings of unclear rows, then a fresh comparison restricted to independently identified faces.
