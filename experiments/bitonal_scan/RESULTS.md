# The 600 ppi CISI scan failed the U5 image gate

**One of five non-target controls met the numeric quality criteria. Four were required.** M-134 and M-301 fell below the retained-tone floor. M-147 and H-8 failed the page-layout threshold. The selected control on M-319 passed. The independent paired review and the U5 target check were conditional on four passes and did not run.

The planted ordered halftone recovered the grey gradient at r = 0.956. Thresholding the same gradient at a single level gave r = 0.828. This checked that the filter distinguishes the two planted inputs. The real checks used five original JP2 members. The archive's published SHA-1 matches the one reported by the source review. [Archive item](https://archive.org/details/masi86corpusindussealsandinscriptionscollectionsinindiavol1askoparapola_301_q)

| Leaf | Control | Layout r | Effective px/mm | Interior mid-grey | Numeric pass |
| ---: | --- | ---: | ---: | ---: | --- |
| 79 | M-134 | 0.882 | 11.55 | 6.75% | No |
| 81 | M-147 | 0.611 | — | — | No |
| 109 | M-301 | 0.868 | 12.27 | 9.15% | No |
| 115 | M-319 | 0.843 | 11.67 | 14.88% | Yes |
| 200 | H-8 | 0.575 | — | — | No |

This result applies to the sealed alignment and filtering rule. The two layout failures leave their object-level quality unknown. No conclusion about sign shape follows. A usable new source for U5 would still need to preserve relief in at least two catalogue-linked Mohenjo-daro targets and satisfy the original blind controls.

[Rule](CHECK.md) SHA-256 `112c1b7d4fd0b76b58247bbf19a8fd780fec9a6fa9f9dbc90185bd8914d134e9`. [Code](check.py) SHA-256 `f079897b1aef8523e56b38005afa1da226ab362f3161fb21132c2f0e49388379`. Both hashes were recorded before processing candidate pages. [Machine-readable result](results.json).

To reproduce, save archive members 0079, 0081, 0109, 0115 and 0200 as four-digit JP2 filenames in a scratch directory. Pass that directory to `python -I check.py --scan-dir` and pass the existing local CISI page JPG directory to `--local-dir`. Run with Python 3.13.18, NumPy 2.5.5, Pillow 13.0.0 and SciPy 1.18.1. Running without arguments runs only the planted control. The downloaded pages stay outside the repository.
