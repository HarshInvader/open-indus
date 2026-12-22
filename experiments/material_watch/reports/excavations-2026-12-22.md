# Dholavira excavation baseline · 22 December 2026

Targeted reading of R. S. Bisht, [Excavations at Dholavira, 1989–90 to 2004–2005](https://archive.org/details/dholavirareportpreliminaryjan2015_860_K)
(ASI, 2015), especially §§8.1–8.2.5, printed pp. 227–333. Add 17 for one-based PDF pages.
The report describes the ten gypsum signs at the North Gate, an eroded stone
inscription reused in the Bailey, graffiti, seals, sealings and two tablets.
The proposed placement above the gate is an inference. The stage summary
on p. 233 does not assign an individual date to every rectangular seal.

- Illustrated seal 127 (p. 288) is accession 25871, National Museum.
  The excavation table (p. 247, row 16) gives grid 47 × 78 × 3, Pit 2 s.b4,
  depth 210–220. Table row 127 (p. 253) is accession 16566.
  [Export row 4201.1](https://github.com/yajnadevam/lipi/blob/fc8813a/src/assets/data/inscriptions.csv#L5158)
  agrees on accession and grid. Row 4189.1 shares the grid alone.
- Tablet 8099 (pp. 331–333) is a likely match for 4302.1 despite a blank
  excavation ID. Only one Dholavira row uses that exact grid string after
  stripping trailing hyphens and spaces. Depth, dimensions, material and scene agree.
- The report gives 225 seals and 60 sealings on p. 233. The sealing list reaches
  61 on p. 329. Entries 52 and 61 both print 43884 but give different loci,
  descriptions and stages (pp. 326, 329). Preserve both records pending a field
  register check. The repeated number does not explain the total by itself.

## Reproduce the count audit

Run `python3 -I experiments/material_watch/dholavira_counts.py path/to/inscriptions.csv`
on the linked Lipi file (SHA-256 `b8dcb325a2e2cd3cde12ac12e7a418b0348e45713c9ee28aad81b645d2ac5ee4`).
The default local Field Cady copy gives the same output. These share a source.
Of 238 Dholavira rows, 85 have simple plus-delimited three-digit sequences
without 000. Two disagree with both count fields, 4161.1 (five codes, six
reported) and 4201.1 (four codes, five reported). Code 547 occurs in one row
across the export. This selection tests internal consistency only. No change
to the transcription, no direct verification of live ICIT and no blind scoring.

## First archive search

Internet Archive advanced search, texts by publicdate 2026-09-23 through
2026-12-22, titles containing Dholavira, Harappa, Harappan, Mohenjodaro,
Rakhigarhi, Kalibangan, Lothal, Indus Valley, Indian Archaeology, Mohenjo
Daro or Chanhu Daro. Four title hits, a climate review, a 1941 Hindi history,
a general history by Jacquetta Hawkes and a property listing. None identified
as a new excavation report at title screening. Other portals and alternate
spellings remain for the first full weekly sweep.
