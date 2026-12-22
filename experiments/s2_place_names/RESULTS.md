# S2 · People linked to places in Ur III records

**Four traceable candidates for Susa, zero verified links between an Indus sign and a name.** These are source references for previously catalogued names. They are not new individuals. The [line list](Susa.csv) records spellings, segmentation, tablet IDs, publication numbers, line references and dates as catalogued. Zero components in dates mean unknown. Findspot differs from the place mentioned.

The [locked search](../../docs/prereg/s16_s21_parallel.md) required a personal name immediately followed by lu₂ and a place in the annotated word stream on one line. It covered 80,181 ORACC epsd2/admin/ur3 documents. This rule is deliberately narrow. It yielded zero rows for Dilmun, Magan and Meluhha. The header-only files record those outcomes. Untagged words, alternate spellings, titles and multi-line records can escape it.

### Second check of the four lines

The [CDLI check](crosscheck.csv) shows why normalised output alone is insufficient. The editions can share underlying readings.

- [Ikbusum, reverse 11](https://cdli.earth/artifacts/123294) has uncertainty marks on the link to Susa.
- [Zariq, reverse 2](https://cdli.earth/artifacts/126594) relies on editorially supplied signs.
- [La.muš, reverse 2](https://cdli.earth/artifacts/131246) has a directional suffix. Do not assume the person's origin.
- [Itizu, reverse 5](https://cdli.earth/artifacts/248907) is the clearest unmarked sequence. It does not identify a seal owner.

### Outside the narrow search

[CTMMA 1, 17, line 22](https://cdli.earth/artifacts/108701) has a title between Nadubeli and Magan. CDLI writes na-du-be-li₂ where the earlier project list has na-du-be₂-li₂. Preserve both readings for review. [Nisaba 15, 371](https://cdli.earth/artifacts/453801) lists Nanasa, Samar and Ali-ahi before the group label on line 5. The seal is recorded as illegible, as on [CUSAS 40, 1582](https://cdli.earth/artifacts/516366). [CUSAS 40, 1354](https://cdli.earth/artifacts/516138) preserves fragments of a title and filiation. No photograph was displayed for these three on 22 December 2026. A ration recipient need not have sealed the tablet.

The Louvre search for Sb 11221 returned HTTP 429. A catalogue search of the local CDLI snapshot did not establish a match. The older notes describe different personal names on that tablet. Neither identification is adopted without the edition or a museum record.

Run `nice -n 20 .venv/bin/python -I experiments/s2_place_names/run.py` with the [ORACC](https://oracc.museum.upenn.edu/epsd2/admin/ur3/) archive at experiments/meaning_classes_seal/raw/ur3.zip. The script regenerates the four place files. The CDLI checks are a separate manual transcription review. Next, expand the search to explicitly tagged titles and group labels with a checked sample of false matches.
