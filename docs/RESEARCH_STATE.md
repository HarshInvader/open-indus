# Research state (read this first every cycle)

The lead (main Claude session) runs the project in cycles: read this file, pick the top queued item(s), run them (usually as parallel Opus agents briefed with docs/AGENT_BRIEF.md), red-team anything positive, log the outcome here, update README if a ranked finding changes, post a short update to the owner. Fable is consulted for planning only, never to run experiments.

## Standing rules
- Goal: an actual reading (sign values / meanings / language) that survives held-out tests. Success test for sound values (2026-11-17, see Log): sound values count only if (a) they are supported by an anchor outside the texts (a name tied to an object, a bilingual, or independently fixed sign values) and (b) they correctly predict texts they were not fitted to, under a pre-registered test, and they survive an independent red team. Our bench alone can refute a key but cannot confirm one. Partial structure is a step, not the goal. Don't stop; when a route closes, open a different one.
- Held-out = `dev_heldout(version=2)` (family split, zero near-copy leakage). v1 leaked.
- Every positive claim gets an independent red-team reimplementation before it enters README.
- Keep a test ledger: every confirmatory test is pre-registered in `docs/prereg/` (hypothesis, prediction, test, threshold) BEFORE it is run on held-out.
- Max ~5 agents per cycle. Prefer cheap, high-information experiments.

## Fresh plan, 2026-11-20
- **Context.** The owner reset the goal to decipherment by 2027, as defined in the README: at least 10 sound values with an outside anchor, held-out prediction and a red team. Standing principle: re-plan from scratch now and then, and compare against this section.
- **How the plan was made.** Fable wrote it without reading the repo; the coordinator then reconciled it with our docs.
- **Verdict.** About a 1% chance of success on the data in hand. Corrected 2026-11-25 (`experiments/decipher_reference_class`): in a coded table of 26 deciphered scripts, the rule "outside names or values, or a known language plus word division" fits every row where the accounts settle it. The fit is 24 to 26 of 26, and the agreement check is inconclusive. Not every decipherment rested on names fixed from outside: Hittite, Meroitic and Northeastern Iberian are counterexamples. The rule also fits 10 of 14 unread scripts, so it is necessary at most. No read or unread script in the table has Indus's profile. Only a digraphic find changes the odds: an Indus seal or impression tied to a cuneiform or Linear Elamite name.

| Fresh-plan route | Status in our docs | Action |
|---|---|---|
| Gulf texts as cribs | Closed: crib_attack_v2 needs ≥ 41 texts, only 9-11 are safe | none |
| Graffiti continuity | Closed (atlas 8.3) | none |
| Solvability bound | Closed (atlas 1.11, KILL) | publish the correction once the 3 Latin cells of Step 1 finish |
| Language first | Partly done; a Proto-Dravidian lexicon is useless without anchors | Direction 3 (substrate vs donor) dropped: already done in a public repo (`docs/prereg/substrate_donor_priorart.md`) |
| New finds with sealed predictions | Partly done: `harp_pack` sealed, waiting for data | wait for data; no new tests |
| Digraphic hunt | Catalogue route exhausted (atlas 9.2) | **NEW: image sweep for stamp impressions** over all openly licensed CDLI/BDTNS photos. Kill test first: it must re-find YBC 5447's Gulf stamp and known Dilmun impressions (`docs/prereg/stamp_detector_priorart.md`) **Update 2026-11-21:** moved to Yale CC0 photos; sealed gate failed (recall 0.44 vs 0.80, 0/5 controls incl. YBC 5447). No sweep (atlas 9.2). |
| Image requests (Irisagrig tablets, BM 120573) | Owen and the BM already emailed; owner rule 2026-11-19: no resends | draft for new contacts only (Messina, Iraq Museum) |

- **Drift flagged by Fable (adopted).**
  - The decipherability-law paper.
  - Paper packaging before a result.
  - About 60 internal-structure tests on the same ~5,000 texts, which the claim ladder says cannot reach sound values.
- **Rule from now on.**
  - Finish only what is already committed: the 3 Latin Step 1 cells and the sealed carver test.
  - Then run no new internal-structure test without the coordinator's OK.

## Neighbouring-fields scan, 2026-11-23 (restart rule)
- **What was read.** Three fresh agents read recent work on Linear Elamite, Proto-Elamite, Cypro-Minoan, Linear A, Rongorongo and ML decipherment. Opened sources, among others: Desset et al. 2022 (doi:10.1515/za-2022-0003); Born et al. 2019 (aclanthology W19-2516); Kelley et al. 2022 (doi:10.2143/IA.57.0.3291506); Corazza et al. 2022 (doi:10.1371/journal.pone.0269544); Steele and Meißner 2017 (doi:10.17863/CAM.11325); Ferrara et al. 2024 (doi:10.1038/s41598-024-53063-7); Luo et al. 2019 and 2021 (arXiv 1906.06718, 2010.11054).

| Script | Lever that worked | Indus analogue | Status |
|---|---|---|---|
| Linear Elamite | Names known from cuneiform, spotted by sign pattern on dated objects | Meluhhan names; Gulf seals | Closed (9.1, 1.10); open only via the Meluhha tablet photos |
| Proto-Elamite | Number systems; subset-sum totals | Numerals vs weights | Closed (6.1-6.5); no Indus totals |
| Linear A | Linear B values checked on place names; constrained fraction search | none (no sister script, no known toponyms) | n/a |
| Cypro-Minoan | Sign-shape CNN clustering | Allograph collapse | Closed (7.7); structure only |
| Rongorongo | Radiocarbon; lunar calendar | Numeral cycles | Closed (5.6, 6.1) |
| ML decipherment | Needs a known related language | Language ranking | Closed (1.8, 1.9) |

- **Recent claims.** Yajnadevam, Kriger and Hunt and SIGIL are already benched; Adelman is NOT (login wall, abstract only; bench2026 "untestable") (atlas 1.1, `experiments/bench2026`). Two more (Academia.edu 105134798; ResearchGate 396643766) are behind logins (HTTP 403), so they could not be benched.
- **Independent read (fresh Fable).** No route meets "open data, not closed, could move toward an anchor". Main reason: every lever that worked imported a known that physically touches the texts; Indus has none on open data. Fable also notes that the success bar assumes a phonetic script.
- **Result.** No new route. Sent today (owner email rule): Rositani (Nisaba archive) and CDLI for photos of P453801 and P516366; Yale's associate curator about Gulf seals on sealed Ur and Larsa tablets. The test for any photo that arrives is sealed in advance: `docs/prereg/meluhha_seal_photo.md`.

## Meaning-level route decision, 2026-11-23 (Fable, per owner rule)
- **Question to Fable.** After the scan, is any meaning-level route unblocked, not closed, and worth running? Candidates: plan 10's two leftovers (M204-M245-M342 rhino vs M204-M245-M358-M342 ox-antelope pair; MD 3378 M184/W343), and an untested variant (copper one-sign faces enriched on seals with the same animal).
- **Fable's advice.** No route qualifies; run nothing new on the corpus.
  - Animal variant: untestable. M346, M362 and M363 never occur on seals (copper only); M184 has 3 seal tokens (checked in M77). The general form is closed (5.7, 7.1).
  - Minimal pair and MD 3378: n = 1 each, with no null and no threshold. A pass would be an anecdote below L2. About 1 in 100.
  - It disagreed with the bar: 10 anchored sound values by 2027 on open data is under 1 in 1,000 by its estimate. Any L4 candidate via the Meluhha photo chain is about 1 in 200.
  - Do next: compute the AAB false-alarm rate on foreign seals and add it to the photo prereg; widen asks to object holders; otherwise wait.
- **My decision.** Accepted. Done now: prereg `meluhha_seal_photo` Addendum 1 (hashed 06:07:45Z). AAB occurs on 3/17 West Asian finds (18%), against 3.8% on all seals. A Nanasa hit is therefore worth about p = 0.18, consistent rather than a lead.
- **Fable advice not taken, and why.**
  - Re-chasing the 17-18 Nov asks (BM, Steinkeller, Owen) is blocked by "no resends" and the 10-day no-follow-up rule.
  - Yale was emailed today (one email per person). A raking-light YBC 5447 request can only go in a reply if Yale answers.
  - New object-holder asks: no further recipients today (3/3 used). Next candidates if a study is blocked on them: CUSAS 40 editors for P516366.

## While waiting on replies, 2026-11-23 (Fable, per owner rule)
- **Fable's verdict.** Nearly nothing: no corpus compute is worth running until replies arrive. Odds unchanged: under 1 in 1,000 for the bar; about 1 in 200 via the photo chain.
- **Its suggestions and my decisions.**
  - Fetch the three login-walled 2026 keys (Adelman, Academia 105134798, ResearchGate 396643766) through the owner's signed-in browser and bench them. **Not done.** Standing rule: login walls are not bypassed. The owner may fetch them and drop the PDFs in; the bench run then takes minutes. RESEARCH_STATE's earlier "Adelman benched" is corrected above.
  - Freeze a scoring rule for a Kalyanaraman table before it arrives. **Done:** prereg `kalyanaraman_key` (hashed 06:58:27Z). It reuses the Yajnadevam method and Monier-Williams lexicon, scores only with at least 15 numbered sound values, and does not score meanings.
  - Iraq Museum request for P516366 photos (draft round6/24). **Queued for 2026-11-24**: today's 3 new recipients are used. Before sending, take the address from the museum's or SBAH's own contact page; if none is verifiable, log and stop.
  - Skipped as not worth it: MUK19 class exclusivity (internal L0/L1); fish = gems and crop-on-jars (underpowered).
- **Outreach this run.**
  - Thread replies to Kalyanaraman and Grasa (coordinator-approved).
  - Shinde not resent: no working official address could be verified.
- **Status.** Idle on compute until a reply lands. The inbox is checked at the start of every run.

## Main-line plan, 2026-11-23 (owner direction; Fable ranking)

**Owner direction.** Never wait on data; the emails are side bets. The main line is:
- (a) the claim bench and a public scorecard;
- (b) function and meaning from non-textual anchors (L2/L3);
- (c) the digraphic hunt, as a long shot.

Internal-structure tests are allowed again when they serve (a) or (b).

**Fable's ranking.**
1. **Known-script certification (a).** Does any sealed score rank a real script's true key above noise-fitted keys at Indus shape? So far only shuffle nulls and planted corpora have been used. This decides what scorecard rows may claim. About 1 day. Refute-only 65%, certify 15%.
2. **Anchor effect-size calibration (a/b).** In read corpora (Latin, Egyptian, Ur III) cut to Indus size, how strongly do word meanings covary with object type? 50%; 2 days.
3. **Scorecard v1 (a).** Sealed tiers covering the benched keys and the 44 meaning claims; inter-rater kappa of at least 0.8. 80%; after study 1.
4. **Counted vs frozen numerals by object type (b).** The count-index NO-GO was a gate error, so it gets a corrected rerun. 1 in 8.
5. **Tripod test (a+b).** Do a key's glosses covary with non-text features? Gate: the true Linear B key must pass. About 1% for any Indus key.
6. **Copper-tablet emblem out of sample (b).** 25% that n suffices.
7. **Edition full-text sweep for stamp-sealed tablets (c).** New candidate 15%.
8. **Open key-table hunt (a).** 40%.

**Fable disagrees on two points:**
- (b) is nearly exhausted: under 1 in 8 for an L2 result.
- Held-out texts do not bind claimants who fitted on the whole corpus; only future finds do.

**Decision.** Start study 1 now. Studies 1-3 from the earlier list are done (see above).

**Study 1 result (`lb_certify`, sealed 18:19:03Z): STOP at the kill test.**
- On held-out Linear B, at Indus chunk lengths with no word division and 74% of signs keyed, the true key scores CPW 2.258. The shuffled-key 99th percentile is 2.301, and keys fitted to noise score 2.37-2.53.
- Atlas 1.1 is downgraded to "unsupported", and the README carries a caution (`experiments/lb_certify/RESULTS.md`).

**Fable's review of that result (per the owner rule).**
- The stop is right, but the headline overstated it. The Homeric skeleton lexicon is saturated: it holds 80 of 81 consonant pairs and 492 of 729 triples.
- The scored segments average 2.47 consonants.
- The noise-fitted keys won mostly by changing segment shape, not by fitting the lexicon better.
- The monotonic control had no power, with one draw per level.

**Fable's re-rank.**
1. **`lb_shape_ladder`.** Same data. Rungs climb from Indus shape to full words with word division. The statistic needs words long enough that the lexicon is not saturated, and the nulls keep shape fixed. It publishes the standard "fit is evidence only at shape X or above".
2. **Anchor calibration, with the Linear B tripod (glosses vs logograms) as its first leg.**
3. **Scorecard v1**, whose tiers depend on 1 and 2.

**Decision.** RESULTS was reworded to keep the claims to this instrument at this shape. `lb_shape_ladder` is sealed and run next.

**`lb_shape_ladder` result (sealed 18:27:33Z).** All controls pass.
- **Refute** (true key above shape-keeping shuffles, IC with LMIN 4) passes from R1 upward: Indus-length chunks, undivided, 100% keyed, 20/20. At R0, with 74% keyed, it fails (13/20).
- **Certify** fails on all undivided rungs (0/20); keys fitted to noise score about 25% higher. With word division it reaches 14/20, under the bar of 16.
- **Standard:** fit can count against a full-coverage key and never for one (`experiments/lb_shape_ladder/RESULTS.md`).

**Fable's next ranking (after the ladder):**
1. Run A: an IC refute of Yajnadevam's key, power-gated.
2. The Linear B opaque anchor leg: do words predict the line's logogram?
3. Scorecard v1.
4. The Linear B gloss leg.

Fable also flagged that the Kalyanaraman prereg was still sealed on CPW. **Decision:** run A, and seal an IC addendum to the Kalyanaraman prereg (18:40:29Z) before any table arrives.

**`yj_ic_refute` result (sealed 18:39:50Z): "untestable with this lexicon".**
- His key does not beat its shuffles (p 0.22-0.27).
- The generous gate failed on partial-key rise.
- Red team (own check plus an independent code read): the planted gate overstated power. The real corpus is formulaic, and its null is twice as wide, so the true power is about 10-25%. The strict-lexicon bug is shared with `a1_key_null --strict`.
- An exploratory fixed strict rerun gives p ≈ 0.026, under the 99% bar.
- Every held published key is now "untestable by fit at stated power". The claim bench's fit leg is closed for current keys.
- The compute lock was released at about 20:00Z (`gulf_seal_hunt2` had long finished).

**Next:** item 2, the Linear B opaque anchor leg (non-textual anchors; it calibrates Indus iconography tests). Fable is designing the seal-ready spec, with red-team lessons on null width and formulae built in.

**Fable's spec for (b).** On its own, the Linear B leg calibrates nothing, because its formulae differ from Indus. The study was re-scoped as `animal_tie_power`:
- **Leg A (primary):** label-swap plants on the real Indus seals. This sizes atlas 5.7 (Q1 classifier) and F14 (sign × animal), at the real null's width.
- **Leg B:** Linear B at Indus shape (one line per tablet, minority classes cut to Indus sizes, two opaque codings, a token-weighted ladder that deletes formula words). It gives a real-script effect size, mapped onto Leg A's ladder.

The Linear B parse uses `damos_items.jsonl` with Fable's rules; my first parser missed `OVIS:m`. **Decision:** adopted as specified. Sealed 20:07:54Z. Kill test passed: Linear B words predict the commodity, AUC 0.871 against a null 99th percentile of 0.761.

**`animal_tie_power` result.**
- Unicorn vs other c\* = +20 points (power 1.0; 0.73 at +10). F14 c\*: shorthorn bull 0.20, elephant 0.40, tiger untestable.
- The 8-class statistic is unusable for sizing, because real labels already pass.
- Red team: the sealed raw-AUC mapping overstated Linear B, since its within-site null is 0.72. On the excess scale, Linear B full = δ 0.23 and names-only = δ 0.07-0.11.
- The Indus null excludes text "about" the animal at Linear B strength only, with a thin margin. Atlas 5.7 and the README are narrowed.
- The lock was released.
- Exploratory follow-up (unsealed): goat-antelope seals carry most of the weak 8-class signal (p 0.005 → 0.065 without them). This is a seal-format effect: short legends on small seals.

**Fable's advice after `animal_tie_power`.**
- Run the seal-to-tablet quoting test next. It is the one non-textual anchor left on data in hand: the same string on two kinds of objects with a known site.
- Build scorecard v1 (a results page) in parallel.
- Odds: Ur III gate 75%, c\* ≤ 0.10 55%, powered negative 40%, quoting found about 10%.
- **Decision:** adopted as specified.

**`tablet_quoting` result.**
- The prereg and code were sealed at 20:24:34Z.
- The kill test **failed**: an Ur III rehearsal (Umma and Girsu legends and bodies at Indus counts and lengths) reached power 0.305 against a bar of 0.8. The bottleneck is the rule requiring p ≤ 0.01.
- The study stopped as sealed, and the Indus statistic was not computed. Verdict: untestable at Indus size.
- The lock was released.
- Next: scorecard v1.

**Scorecard v1 result.**
- The prereg and 65 rows were sealed at 20:28:11Z. Two blind raters reached kappa 0.842 against a bar of 0.8, and a third settled the 8 split rows.
- Nothing is at A or F. S 10, R 7, U 21, P 11, N 16.
- Calibration: the true Linear B key rates S and noise-fitted keys rate U. Yajnadevam U; Pierson R; Fairservis, Rao, Kalyanaraman and Adelman N. Our findings: 8 S, 2 P (#2, #8), 1 U (#7).
- Published as `site/scorecard.html` (noindex), with update entries for it and for `tablet_quoting`. See `experiments/scorecard_v1/RESULTS.md`.
- The main-line (a) deliverable now exists.
- Next: ask Fable for the next ranked study.

**Fable's advice after scorecard v1.**
- **Next:** a corrected rerun of counted vs frozen numerals by object type. It is the only item left where a positive would be a new function finding.
  - Index: a count-likeness index per numeral head.
  - Contrast: tablets vs seals, on distinct texts, stratified by site.
  - Null: object labels permuted within site.
  - Kill test: Latin (frozen vs counted) and Ur III (legends and year formulas vs bodies) at Indus size, with power ≥ 0.8 at the real null's width. Proto-cuneiform is dropped as the known answer, since it has no frozen numbers. The prereg must report the old NO-GO beside the new gate.
  - Odds: gate fails 45%, powered null 35%, positive 12%.
- **Backup or parallel:** seal the corpus-only P rows (MUK19 class exclusivity, Parpola vel, Murukan partners, vata-min, sign 193) as one batch with plant-gated power. This shrinks P; the outcomes are predictable.
- **Drop:** tripod, copper emblem, and standalone anchor calibration, which is folded into each kill test. Fish = gems waits for blind coding.
- **Odds:** 10 anchored values by 2027 is under 1% without (c) or a new find. The realistic product is the scorecard plus sized nulls.
- **Decision:** run the numerals rerun next. Check the null width in a rehearsal before sealing the bar.

**`numerals_by_object` result.**
- Sealed at 20:41:22Z after a Latin-only feasibility check.
- Kill test: Latin at Indus sizes, power 1.0, gap 0.93. Planted c\* = 1.0 index units.
- Real D = −0.38, negative at both sites. This is a powered negative for "tablets carry counted numerals".
- Exploratory: tablets are more frozen than seals (reverse tail p 0.0005). Their numerals are fixed pairs.
- Atlas 6.10 added. Lock released.
- Next: Fable's backup, a sealed batch of the corpus-only P meaning claims.

**Scorecard addendum 1 (stale catalogue).**
- While preparing that batch, I found 4 of the "P" catalogue rows had been tested on 2026-11-20 and 2026-11-21: `bead_workshops`, `parpola_rules34` (vel and Murukan) and `weight_sign`. The catalogue was never updated.
- Fixed in `build_catalogue.py`. Addendum 1 to the scorecard prereg was sealed at 20:44:06Z.
- Two new blind raters agreed 4/4: fish = gems U, vel U, Murukan S (fixed pair M403 → M87 only), sign 193 U.
- Counts are now S 11, R 7, U 24, P 7, N 16.
- **Fable's batch shrinks to MUK19 class exclusivity and vata-min.** Vata-min needs the fig sign identified first.
- The other P rows are blocked or need new data: beadstring (sign not identified), stroked jar (rare), SIGIL, and our #2 and #8.

**Fable's re-rank, after the batch shrank.**
- Pick (b): a held-out test of today's fixed-pair finding, on ICIT tablets with no M77 copy, against seals. The seal comparison serves as the kill.
- Then (d): scorecard v2 infrastructure, with status pulled from experiment folders.
- Skip: class exclusivity (by-eye mapping), copper split (no real split) and idling.
- **Decision:** adopted.

**`tablet_fixed_pairs` result.**
- Sealed before any ICIT numeral was read.
- Untestable: 5 out-of-sample tablet tokens on the five heads (2 of 5 match), against a minimum of 10. Seals 15/34 (descriptive). Copper 6/6 is secondary, being the same objects.
- Stays exploratory. Next: scorecard v2 infrastructure.
- 2026-11-23 scorecard v2 infrastructure DONE (commit ba8f502; experiments/scorecard_v1/staleness.py, RESULTS.md "v2 infrastructure"). It diffs each row's evidence content (catalogue row, atlas section, README row, results file; gitignored files compared by modification time) against the commit holding its current rating. Planted check: against the v1.0 rating commit it flags exactly the 4 addendum-1 rows. A first draft that compared commit dates flagged 45 of 65, so it was dropped. Now 0 flags. Rule: run it after any study that touches a row's evidence; flagged rows are re-rated blind as in addendum 1.
- 2026-11-23 Fable advice after v2 infrastructure (asked: next study). Fable disagreed with "clear the P rows": only FUN-sigil supports a real study, and the scorecard's weak point is that every rater is ours.
  - (1) sigil_heldout: fit SIGIL on dev, score on held-out with statistics outside its 6 criteria (bigram log-loss, fixed-pair rate, sign x object type). Kill test: the statistics must reject SIGIL fitted to Linear B and Ur III at Indus shape (power >= 0.8) and pass a planted true-emblem corpus (false alarm <= 0.05). Fable's guess: gate fails 60%, S 25%, R 15%.
  - (2) Count-gated mini-batch for vata-min and stroked jar, using the claimants' own sign numbers.
  - (3) An open key-table hunt.
  - (4) One outside blind rater on a 15-row sample (owner's call; costs an outreach slot).
  - Drop or relabel by sealed addendum: OWN-8 (no split possible), OWN-2 (descriptive), beadstring (inherits fish-gem power); class exclusivity stays skipped.
  - Odds for the bar unchanged at under 1%.
  - **Decision:** take sigil_heldout. Check on the code: the rebuild in lvc_corpora.sigil() has fixed parameters and no fit entry point (the paper gives no urn parameters), so the fit procedure is a design choice that goes back to Fable before sealing. Item (4) is noted for the owner.
- 2026-11-23 Fable design for sigil_heldout (second consult): fit = role induction (9 SIGIL roles, one per sign type) plus hard EM with a latent 4-region mixture, not ABC. Statistics S1 skip_cmi, S2 bigram gain, S3 multi-sign segment share, S4 position polyvalence; 200 synthetic corpora per test, Holm. Kill test: Ur III and Linear B at Indus shape, >= 40/50 rejected each; planted SIGIL (stock + jittered) <= 5/100; slot <= 2/20.
- 2026-11-23 sigil_heldout fitter ceiling (generated data only, before sealing). With the true roles the parser leaves 0.07% of SIGIL texts unparsed. With induced roles: hard EM alone 98%; plus the class-bigram stage restricted to SIGIL transitions 43-58%; final fit 46%. A constrained Baum-Welch HMM initialisation (hmm_init.py) did not lift it (95% alone, 41-64% with stage 1). On the coordinator's instruction, tuning stopped here. The ceiling is stated in the prereg, and epsilon is reported rather than used as a reject rule (Fable's eps > 0.20 rule would reject every planted corpus). Sealed 22:57:46Z (prereg, run.py, hmm_init.py). Kill test running; my expectation is that the planted false-alarm gate fails.
- 2026-11-23 sigil_heldout DONE (experiments/sigil_heldout/RESULTS.md). KILL TEST FAILED, untestable, Indus held-out not read. Every corpus was rejected: Ur III 50/50, Linear B 50/50, planted SIGIL 98/100 (bar <= 5), slot 20/20, heraldry 10/10, khipu 10/10. Cause: the fitter ceiling (eps 0.40-0.45 on SIGIL's own output). FUN-sigil goes P -> U, pending a blind re-rating with the next batch. Atlas 3.3 updated. Next: count-gated mini-batch for vata-min and the stroked jar (Fable item 2).
- 2026-11-23 mini-batch (vata-min, stroked jar) BLOCKED at sign identity, no data read. Mukhopadhyay 2019 (doi:10.1057/s41599-019-0274-1, opened) names the three stroked-jar MET signs only as inline glyph images (one of them added after IDF-80, citing Mahadevan 1977:25), with no sign numbers. Under Fable's rule (sign identities only from the claimant's own numbers), the count gate cannot be applied. Parpola's fig sign (2010 pp. 19-21) is also not yet located with a number. Unblock: (a) two blind agents independently map the claimant's glyph images to Mahadevan numbers, and a mapping is used only if they agree (same pattern as the scorecard raters); or (b) find the numbers in the claimants' other papers. Ask Fable which, or drop both to U-by-mapping in the next scorecard addendum.
- 2026-11-24 coordinator: use option (a) (two blind mappers), after 10 minutes checking the claimants' other papers; leave the outside rater with the owner; Iraq Museum email allowed today under the email rule; run the SIGIL re-rating.
- 2026-11-24 signmap DONE (prereg signmap_figfish_strokedjar sealed 03:58:03Z; addendum 1 03:59:53Z; experiments/signmap/RESULTS.md). No numbers in the claimants' other papers (web search; harappa.com Cloudflare block not bypassed). Blind mappers agree on 8/9 first choices. Stroked jars img1-3 = M343/M344/M345 (high). Fig: M326 vs M325 (low), so PAR-vata-min is untestable by mapping. Stroked-jar count gate 263 >= 30. Sealed pottery test: pooled 17 vs 23.0, ratio 0.74, power 0.96, so REFUTED by the catalogue's own kill condition. M343 0.38x (already seen in self_label, stated); M344 1.25x; M345 2.0x on 5 texts, p 0.09, exploratory.
- 2026-11-24 scorecard addenda 2 and 3 (blind raters G/H, I/J; all agree): FUN-sigil P->U; MUK19-stroked-jar-MET P->R; PAR-vata-min P->N. Counts now S 11, R 8, U 25, P 4, N 17. finalize.py applies the addenda; the page note says "re-rated after a new sealed test". Site rebuilt locally, not deployed.
- 2026-11-24 outreach SENT: Iraq Museum photo request for CUSAS 40, 1582 (P516366; seal impression and edges), to the SBAH Relations Department (address from the official SBAH contact page). AgentMail message id <010001a20bb9140c-847fe3e9-6fad-4ebe-9da1-7e2f2fa8ba51-000000@email.amazonses.com>. First new recipient of the day. No follow-up before 2026-12-04.
- 2026-11-24 BOUNCED: the Iraq Museum request above returned a permanent delivery failure (AgentMail, 04:03Z). Logged in round6/send_log.json. Checked 2026-11-24: the official SBAH page lists only that same address; the Ministry site (mocul.gov.iq) returned 403, not bypassed. No other official address, so the request is PARKED (no guessed addresses).
- 2026-11-24 key-table hunt DONE (experiments/key_hunt/candidates.md; links only, nothing downloaded). No public key has full coverage. Benchable after transcription:
  - Scott (Dunn) 2026 MahaSamVani v3 (Zenodo 21522783, CC BY-NC-ND): Mahadevan order, about 350 signs, about 95% token coverage.
  - Venkatesan 2025-26 (GitHub Sukii/decipher-ivc): about 290 signs, about 91%, many multi-valued.
  - Field-Cady mapping (local, MIT): 100 signs, 82%, below refutable coverage.
  - Benching any of them needs a 95%-coverage point on the lb_shape_ladder calibration first (now only 74% and 100%).
- 2026-11-24 Fable: new studies, prior art checked. Fable says six, not ten; none moves the 2027 bar.
  - Ranked: (1) meaning-tier calibration on a read script (Linear B / Ur III at Indus shape; about 30 true and 30 matched false claims written by a blind agent; tests plus raters must reach AUC >= 0.8 with true-rated-R <= 10%), start now, 60%; (2) R-row symmetry audit across editions and sign lists, 75%; (3) anchor-recovery ceiling for L2 in Linear B, 60%; (4) tablet picture x text classifier on distinct moulds, 40% powered; (5) non-Claude rater panel (needs a free model route, unverified), 80%; (6) a "what would settle it" table for the U rows (bookkeeping).
  - Decision: start (1). Queue a 95%-coverage ladder point plus the Scott key bench behind (2).

## Next unblocked studies, 2026-11-23 (Fable list; owner's standing order: never idle)

**Fable's verdict.** Fewer than 5 studies are worth doing. None can reach L2 or above on open data. The coordinator's candidate (more register-confirmed round seals) is an audit as posed: no new round texts are on hand, and shape confirmation adds 1-2 objects at most. Fable folded it into study 1 as a rider.

**Ranked list.**
1. **Hunt open literature (2010-2026) for new inscribed Gulf-type or foreign Indus seals**, then score the frozen forward predictions F1/F2. Kill gate: at least 8 new texts with a drawing or transliteration. Odds of 8 or more: about 5%. Level L0/L1.
2. **Reopen atlas 1.10 on the shape-defined round set** (35 texts vs 12): do the residues look like syllabic names? Kill: planted power of at least 0.8. Pass odds: about 5%. It can only refute, since the discovery set is reused.
3. **Do round texts share an order among themselves?** Leave-one-out model on round texts only; kill on power. Pass odds: about 10%. Level L0; it splits "own language" from "free word-sign strings".
4. **Forward prediction: person sign first on Mesopotamian round seals vs Bahrain ones.** Scoreable: about 3%.
- **Rejected:** board #51 (duplicates name_anchors), #4 (crib gate), #47-49 (paper work), Tamil-Brahmi, the image sweep, and neighbouring-field levers.

**My decisions and results.**
- **Study 1: STOP by the count gate.**
  - Prereg `gulf_seal_hunt2` (hashed 17:50:45Z); `experiments/gulf_seal_hunt2/RESULTS.md`.
  - 0 new eligible texts in roughly 70 open sources.
  - Found: open drawings (Vidale, Desset & Frenez 2021, Fig. 4) of 3 listed but untranscribed objects (UR-07, UR-09, BAHRAIN-02); and a possible label error in ASMAR-01 (OIC 16 shows no Indus signs).
  - Shape rider: no change, still 3 of 8.
- **Study 4: NOT SEALED.** Its premise fails on current data. Person-first is 1 of 7 Mesopotamian round texts vs 3 of 8 Gulf round texts (home square seals: 125 of 1,865 = 6.7%). A forward prediction pointing against the data in hand is not worth sealing.
- **Study 2: STOP, untestable.** Planted power is 0.22 against a bar of 0.8: short residues cannot show a syllabic signature. Atlas 1.10 is downgraded from "refuted" to "untestable" (`experiments/round_name_shape/RESULTS.md`).
- **Study 3: NO ORDER FOUND among round texts.** Excess -0.10 bits/sign, p = 0.83, at power 0.995 (home sets of the same size: 0.95). This favours "strings with no syntax" over "a second order system" (`experiments/round_own_order/RESULTS.md`).

## Established (cycle 0-2, see README)
Order is grammatical; logo-syllabic (~400 signs); ticked fish -> closer slot; Gulf round seals break Indus order; M109+M59 fixed; object-type registers; L-R reversals real; copper tablet text+picture types; functional reading (11 roles).
Closed/negative: published phonetic keys = chance; no Ventris grid; statistics can't pick language; animals not in text; no sign tied to picture on seals; numerals != weight series; unicity: related-language decipherment looked flat with more text under weak search; corrected 2026-11-20, it is pair-dependent (Latin/Italian 0.62-0.66 with heavy search; see docs/prereg/search_scaling_correction.md); at Indus size (2.5k) mixed: 1 solved, 1 search-limited, 1 objective-limited of 3.

## Queue (top = next)
0. [cycle 3, running] internal_phonetics (complements, homophone transitivity, ligature decomposition, silent determinatives); typology (syllabic vs logographic name cores; Gulf seals as phonetic foreign names); administration (line-2 person graph, offices by locus, docket arithmetic, tall strokes as dates, Lothal sealing backs).
0a. [cycle 4] Fable 5.2 plan (experiments/fable52_plan.md, via `codex exec -m claude-fable-5-2 -s read-only` with a self-contained brief; t3 threads hang). Its top picks:
   F1 bipartite vs compound pair graph (emblem x name vs compounding); F2 numeral-distribution per following sign (count vs calendrical name vs frozen lexeme); F6 long-text (10+ signs) parse residue vs heraldic/khipu/Linear B; F5 Maya-style one-to-many substitution X<->YZ with power calibration. [cycle 4, running: F1+F2+F6 'pair_numeral_long'; F5 'substitution']
   Later: F3 rank ladder vs seal size/material (CISI); F4 modifier paradigm from photos; F7 toponym test (site-exclusive sequences travelling on sealings); F8 generational turnover (HARP strata); F9 co-sealing network; F10 metrology of inscribed objects; F11 naming-system simulation (Sangam, gotra, Mixtec, Chinese, blazon). Blind spots to fix: re-run key findings under Wells/Parpola sign lists; type-vs-token reporting; add real short-label writing (Linear B nodules, Egyptian jar labels, Proto-Elamite tags) to the language_vs_code calibration set; pre-register what counts as a reading (external correlate).
0h. [cycle 10] Fable plan 7 (experiments/fable52_plan7.md): odds of an L2/L3 anchor from data in hand are low; run at most these, then move to trigger-driven monitoring (triggers: outreach replies, CISI vol 3, HARP sherd database, hi-res images, new finds). G1 M99 relator test (X M99 Y with X, Y attested as whole texts; Ur III dumu known-answer) [running N6]; G2 genre detection floor at ~2,300 texts (closes genres-from-scratch with one number) [running N7]; G3 M342 jar sign off-site vs pottery (kill <1.25x; note self_label found M342 RARER on pottery); G4 seal missing forward predictions (M342 by vessel form, M328 scene tablets, shape-only list on CISI vol 3; round opener dropped after N5). Round-seal numeral opener (Fable item 3) already killed by N5.
0g. [cycle 9] Fable plan 6 (experiments/fable52_plan6.md): earlier verdict stands; 4 last in-hand tests + the synthesis. Running: line_breaks (E1: do line wraps fall at slot boundaries); direction_time_animal (E2 reversed-direction class, E3 which slot carries time, E4 animal-less seals compensate); grammar (B: validated positional grammar + docs/GRAMMAR.md + restore.py; Gulf negative control, Ur III positive control). Fable: after these, more cycles on the same texts add forking-paths risk; put time into the write-up and data acquisition.
0f. [cycle 8] Fable plan 5 (experiments/fable52_plan5.md): six in-hand L1 tests. Running: T2+T3 slot_novelty (Baayen productivity per slot; opener-closer MI beyond bigrams); T4+T6 space_and_sealing (slot omission vs seal area; sealings vs seals closer profile, leave-Lothal-out); T5 site_signal (site from unique texts, beta diversity). T1 haplotype blocks DROPPED: redteam_identifiers showed short cross-site repeats are chance collisions, which answers T1's question. Skipped per Fable: locus enrichment, Sukhotin, kin elements. Fable: none yields a reading; after T6 progress needs data.
0e. [cycle 7] R3 scene_text DONE (see log).
0e. [cycle 7] Fable 5.2 plan 4 (experiments/fable52_plan4.md): verdict = closing sprint, then trigger-driven monitoring. Sprint [running]: S1 pre- vs post-firing vessel marks; S2 bangle oval M373/M374 prereg on ICIT bangles; S3 unseen-species (Chao) estimate of total distinct texts per site (identifiers don't saturate, offices/commodities do); S4 identifier repulsion (co-found seals more distinct than null = authentication tokens). Skipped: graphic Zipf (a 9th lang-vs-code discriminator), ML allographs (resolution), trade networks. Human-access priority: 1 HARP context DB (Kenoyer/Meadow: lot, stratum, dims, masses); 2 curator emails for sealed Meluhha tablets; 3 CISI vol 3; 4 hi-res Harappa tablets; 5 museum masses; 6 RTI BM 120573 / Sb 9382.
0d. [cycle 6] Fable 5.2 plan 3 (experiments/fable52_plan3.md). ADOPTED claim ladder: L0 structure (done), L1 function (largely done), L2 semantic field anchored by a non-textual covariate on held-out, L3 denotation (one sign tied to one referent via depiction/arithmetic/physical measure), L4 phonetic value (unreachable without a bilingual/human leads). Goal = 3-5 L2/L3 anchors + full numeral grammar (Proto-Elamite standard) + negative atlas + sealed prediction registry.
   R1 numeral system grammar (is 12 a unit? bundling, 1+12 pairs) [running]; R3 scene-element x sign on narrative tablets, single prereg hypothesis M328 x offering scenes [running]. Later: R2 tablet deposits as archives (tier x mould multiplicity per lot); R4 physical magnitude of inscribed objects (tool mass, vessel capacity, bangle diameter); R5 sealing function (door/jar/bundle) + co-sealing asymmetry; R7 assemblage co-occurrence (craft areas, 2-site replication). R6 dropped (chronology weakened). R8 human leads: send curator requests (owner).
0c. [cycle 5] Fable 5.2 plan 2 (experiments/fable52_plan2.md). Top bet E1: M328 docket as a vessel/measure (shape match to vessel held by kneeling figures on tablets + stroke count vs physical quantity) [running]. Lottery ticket E6: remote hunt for non-cuneiform seal impressions on Girsu/Gu'abba Meluhha tablets (CDLI/BDTNS photos) [running]. Later: E2 self-labelling objects (sign depicts object it is written on); E3 numeral 7/12 peaks vs reference quantity classes; E4 carver-hand clusters from animal motif -> slot entropy within hand; E5 sealing-back function (door/jar/bale) vs closer/title; E7 potter's-mark genealogy of frame signs; E8 roof modifier vs context; E9 stratigraphic half-life per slot.
   STOP list (Fable 5.2, adopted): language-vs-code discriminators; phonetic alternation/complement searches; long-text parsing; toponym search; more sign-list runs; seal-size/status ladder; cognate decipherment after the current run reports.
0b. [superseded] Fable 5.2 second-opinion consult, T3 thread mcp:launch:d1582dafaed97ef5b2908d221a05df7523207697046ed26092f09e9309091f00. HOW TO REACH FABLE 5.2: t3_thread_launch with modelSelection {provider: codex, instanceId: codex, model: claude-fable-5-2} (Codex via the Oncourse proxy). OpenCode route fails (expired key). Planning only.
1. [done cycle 3] Fable 5.1 planning consult -> plan merged as items above and below.
2. [cycle 3, running] Word-level cognate decipherment (NeuroDecipher/Snyder style) with planted controls, vs Proto-Dravidian (DEDR), Sanskrit, Munda, Elamite, Sumerian.
3. [done cycle 3] Blind iconic rating of signs vs CISI photographs; sign-shape -> referent identification.
4. [cycle 3, running] Project-wide multiple-testing ledger (FDR across all ~60 headline claims).
6. Fable 5.1 long shots: physical digraphic hunt (BnF chlorite bull seal, Kjaerum Failaka sealings); copper-tablet types as calendrical series; freeze-and-predict on new finds (CISI 3.4, Rakhigarhi, Failaka F6) with hashed predictions in docs/prereg/.
7. Closer/opener allomorphy conditioned on neighbour class (sandhi/agreement test).
5. [cycle 3, running] Meluhha cuneiform onomastics: mine ETCSL/CDLI for Meluhhan persons, goods, places; derive testable name-structure predictions.

8. [queued 2026-11-21, review 2 referee extras for paper 2, NOT run] (docs/paper/uniformity/REVIEW_2.md Part C)
   U1 shared-carver reading (C1.1): can uniform texts come from a few specialist carvers? Test idea: carver-hand/style groups (Jamison) x text similarity across sites; needs style labels. Discussion now names the reading.
   U2 merged graphic variants (C1.2): sign lists erase allographs and ligature habits; needs per-site sign images (CISI) to test local variants. Limitations now say the null is about normalised sign identities.
   U3 Harappa within-city floor [DONE 2026-11-22, experiments/uniformity_referee_checks/]: Vats mound F vs other mounds (M77 seals, n 59) UNDERPOWERED (power 38-56%), delta -0.019 CI -0.185/+0.143; Harappa random halves (n 92-122) all CIs include 0, upper limit 0.14 where powered. ICIT has no locus; no campaign/period split large enough.
   U4 joint resampling of shared MD texts [DONE 2026-11-22, same dir]: every interval still includes 0 (joint m* 0.077-0.102; 0.105 under a 2nd seed); independent at 20 draws gives the same, so the narrowing vs R1 comes from more draws, not jointness. Prereg 400f20b pushed 31 s before first draw.
   U5 reversed pair W032 W031 at MD (C1.2): 3 MD seals, 6 Harappa tablets (LITERATURE.md L111); same mark as Chanhu-daro W031 W032 / M93 read the other way? Photo check with the M93 lead in docs/HUMAN_LEADS.md.

## Log
- 2026-11-14 cycle 0-2: corpus built and verified; 10 agents; red team; split v2; revalidation (all 4 top claims survive). See README.
- 2026-11-14 cycle 3: iconography DONE (experiments/iconography). CISI vol 1-2 photos obtained (raw/cisi). Copper substitution signs do NOT resemble the pictures they replace (blind match 5/24 vs 3.27 chance, p=0.22; kappa 0) -> they are tablet-type emblems, not drawings of the animal. Referent catalogue top-120 (kappa 0.85, Claude raters only). Referent class does NOT predict grammatical role (36 tests, only numeral=numeral survives). Lead (n.s.): fish signs over-represented among frequent promiscuous (phonetic-like) signs. Next: human raters (crops in blind1/, blind2/); CISI vol 3.
- 2026-11-14 cycle 3: administration DONE (experiments/administration; prereg hash-frozen). 0/14 pre-registered relational tests positive. No person graph (line 2 not attested as other texts; no 'son-of' sign). Titles/openers don't cluster by locus; Mahadevan citadel M267 vs lower-town M293 refuted (weak power). Side-2 tall-stroke count varies for same side-1 text (not rank), no bundling bound, no rise with phase (not dates). Lothal sealing backs: no commodity sign (only the elephant-seal text on boxes). CLOSED routes: relational readings via person graph/locus/dockets/dates.
- 2026-11-14 cycle 3: typology DONE (experiments/typology; prereg). Name cores = 1-2 WORD SIGNS in free order, not syllabic spellings: 34% one-sign cores and 80% of tokens in longer cores also stand alone (all syllabic refs <=14%/11%, survives 60% parse-noise control); positional freedom 0.96 (fixed-slot code refuted). Formal verdict inconclusive (4/5 prereg passed; fixed-partner 0.89 vs 0.93 threshold). Gulf 'phonetic foreign names' REFUTED (more varied, not repetitive; person/number signs 51% vs 25%). => Phonetic routes weakened; target = meanings of single core signs. NEW: head-direction test in 2-sign cores (Sumerian head-initial vs Dravidian/IA/Munda head-final).
- 2026-11-14 cycle 3: internal_phonetics DONE (prereg). No phonetic complements, homophone sets, ligatures or silent determinatives detected; ligature candidates (M343-5, M348, M190, M103+M403) firmly refuted; others weak negatives (low power at Indus size; v2 held-out has few near-copy families by construction). Openers M267/M391/M293 are not spelling variants. Phonetic-leak route effectively closed with current data.
- 2026-11-14 cycle 3: ledger DONE (docs/test_ledger.csv, 275 rows, ~14,100 tests). Survive all-tests BH: order, six+fish, registers, L-R reversal, ticked fish (ICIT). Gulf survives confirmatory BH only. README updated: #2 descriptive, #7 restated, #8 exploratory, #9 restated.
- 2026-11-14 cycle 3: meluhha DONE. No anchor in print. Secure Meluhhan names only na-na-sa / sa-ma-ar (Irisagrig, Su-Suen 6-9). Best anchors need PHYSICAL imaging: (1) Ur-Lamma's sealed receipts at Gu'abba; (2) re-read seal impression CUSAS 40/2 1582; (3) BM 120573 legend (sak-ku-si). Doubled first signs real (5.1% vs 2.2%) but are doubled word signs (M245 49%).
- 2026-11-14 cycle 3: core_semantics DONE (prereg 8/9). No head direction (Indus 0.47; Sumerian-type ruled out); recurring pairs have FIXED order (91%; held-out 115/138, p=3e-16) = lexicalised pairs. Fish family is a lexical class with stable partners (M53, M387, M343, M171, M389); fish-as-deity not supported. Number-name candidates (dev): M284, M19, M409, M287, M197, M403. Exploratory: fish first in 70% of fish pairs.
- 2026-11-14 cycle 3: language_vs_code DONE (prereg). 8 discriminators calibrated on 14 language + 6 code systems at Indus size: best classifier balanced acc 0.61 (calls 3/6 codes 'language') -> NO discriminator has power. Indus P(language) ~0.5 (0.49 dev, 0.51 held-out). Long-distance dependency, Menzerath, vocab growth, abbreviation all track word-sign vs syllable, not language vs code. Language-vs-code is UNDECIDABLE from internal statistics at this size. Power would need real non-linguistic seal/emblem legends of same genre, longer texts, or meaning-dependent features.
- 2026-11-14 cycle 4: Fable 5.2 plan received via codex exec (experiments/fable52_plan.md); merged as queue 0a. Launched pair_numeral_long (F1+F2+F6) and substitution (F5). Still running: cognate_decipher, new_finds (+3 regional search agents).
- 2026-11-14 cycle 4: new_finds DONE (experiments/new_finds). 13 predictions hash-frozen (docs/prereg/HASHES.txt) + score.py ready. ~190 post-2010 objects checked: almost all already in ICIT (it absorbed publications to ~2018, incl. Dholavira 2015 report). Only 12 truly new, 2 scorable -> verdict UNTESTABLE. Correction to brief: only 38% of complete M77 seal texts end in jar M342 (80% of jar tokens are line-final). Unlock: Fuls Corpus of Indus Inscriptions (2022-23), CISI 3.2/3.3, IAR 2012+, Binjor/Rakhigarhi 2021-24 reports, harappa.com via a normal browser (human).
- 2026-11-14 cycle 4: pair_numeral_long DONE (prereg 8/12). F1: name pairs are COMPOUNDS from one sign stock (80% of signs in both positions; polarization +0.075 vs 0.60-0.85 in clan+given/Ur III/Sanskrit refs) -> emblem x individual and fixed modifier x head CLOSED (one-stock Chinese-style given names not excluded). F2: most numeral+sign pairs are FIXED number-names (tall2+M59, tall3+M211, short7+M194/M197, short3+M190/M403; held-out 29/40 keep value, p=5e-5); M162/M169/M328 behave as COUNTED items (commodity/unit candidates); no calendrical (Mixtec) naming; 12 = notation ceiling. F6: 10+ sign texts are ONE stretched template (parse 67% vs 21% concatenated labels, p=0.001), no syntax beyond the seal template. -> red-team queued (F2, F6). Next: F10 metrology for M162/M169/M328; hash number-name list as new-finds predictions; F11 naming simulation.
- 2026-11-14 cycle 4: redteam_pnl DONE. A (number-names) SURVIVES WEAKENED: 29/40 replicated, robust to numeral segmentation, families (18/23), ICIT new sites (15/20); but tall2+M59 gives 15/16 hits and preceding sign is equally fixed -> defensible claim = "fixed multi-sign formulas containing a numeral" (tall3+M211 is the M336-M89-M211 title block). B (counted items M162/M169/M328) FAILS (code bug in ll_spike; corrected 13/25, p=0.079). C (long texts = one template) FAILS: concatenation null was rigged; bigram-from-short-texts parses equally (0.64 vs 0.67). Long texts uninformative. F10 metrology deprioritized (counted-item premise failed).
- 2026-11-14 cycle 4: signlist_robustness DONE (12 alternative sign lists, prereg frozen, 108 ledger rows). All 9 headline tests keep direction everywhere. Survive every list: #1 order (worst 31% vs 5.5%), #6 registers, #10a cores, #9 parse, #11 fish class. Sensitive: #3 ticked fish (effect size stable 0.54-0.63 vs 0.06-0.15, but p=0.09 under fish lumping / ICIT with dups: power loss), #5 six+fish (fails only when six lumped with three AND fish lumped), #7 L-R (ICIT p=0.0013 vs 0.001 bar), #10b fixed order (0.71-0.74 vs 0.75 bar under coarse image lists). Parpola concordance not freely available (Fuls 2023 catalog has it).
- 2026-11-14 cycle 4: substitution DONE (prereg). No Maya-style X<->YZ phonetic alternation: 11 filtered dev equations vs 12.5+-7.3 in planted nulls; 0/11 replicate held-out. Replicating swaps are all slot/paradigm swaps (M12=M342 M176, fish pairs; M336 M89 fills the fish slot). Bound: alternation on >=~20% of word tokens unlikely (P<=0.08); <=10% not excluded. Calibration: Ur III seal legends at Indus genre give ~450 equations, none phonetic -> genre itself hides phonetics. Next for this route: multi-impression names (power rises with copies per name).
- 2026-11-15 cycle 4: toponyms DONE (prereg, Bonferroni 8 tests). No travelling place names: site-enriched sequences are NOT over-represented on sealings elsewhere (ICIT 66 vs 71.9, power 0.83 for 3x; all ICIT ratio 0.93, power 0.93 for 2x); reverse test also null. Local vocabulary weak (ICIT p=0.0005, M77 held-out n.s.; mostly numerals). Strongest local item: Chanhu-daro end mark M93 (10/10 M77, 8/9 ICIT, never on sealings elsewhere). Dholavira signboard signs not Dholavira-specific (exploratory). 4 site-bound items frozen as new-finds predictions (docs/prereg/2026-11-15_toponym_predictions.md).
- 2026-11-15 cycle 4: modifiers DONE (prereg; 17 modifier classes, 145 signs decomposed blind from drawings). NO modifier paradigm: only corner ticks shift slot (dev q=0.039; held-out p=0.0015; ICIT p=0.0005) -> #3 strengthened. Ticks on non-fish bases inconclusive (oval family M404/M388 consistent). Strokes inside jar/cup move it away from end (held-out 3/3, restates jar+strokes != jar). All other classes null at power >=0.8 for tick-sized shifts. LEAD: roof over a sign -> more text-initial (held-out 5/0, ICIT 6/0; q=0.21) -> freeze as prediction.
- 2026-11-15 cycle 4: rank_ladder DONE (4/11 prereg survive Holm). Frame-sign order near-transitive (1% cyclic triads vs 22% shuffle) = template, NOT a status ladder (position vs seal size rho -0.077, n.s.). POSITIVE (needs red-team): dev-picked title signs replicate as a group on seal size (held-out p=0.0009): M249 (head of M249-M161 block) seals ~22% smaller (Holm p=0.046); M336 (M336-M89-M211 block) ~19% larger (p=0.07/0.014). Emblem tracks size: no-animal seals ~34% smaller, zebu ~42% larger. Emblems don't co-vary with titles (p=0.75). Material untestable. Caveat: MD/Harappa sizes from one 1930s measurer.
- 2026-11-15 cycle 4: short_labels DONE (prereg). Genre-matched calibration (6 real short-label writing corpora: Ur III/OB/OAkk seals, Linear B, Linear A, Egyptian titles, Latin stamps; 7 real codes) still has no power: LOSO balanced acc 0.69 (perm p=0.20; gate 0.80 FAILS). Indus P(language)=0.503. Nearest: Egyptian name+title phrases, pop chord phrases, Ur III seal legends. Language-vs-code stays UNDECIDABLE; missing comparator = a real emblem system of seal genre (Pictish data not public). Exploratory: first-last sign dependency present in codes, absent in most short writing and in Indus (-2.03) -> needs own prereg.
- 2026-11-15 cycle 4: genre_alignment DONE (prereg; 5,252 Ur III + 2,763 OB seal legends, slots tagged by rule). Closer = 'servant of' NOT supported (pre-registered null). Connective M99/M123 aligns with the 'son of' (dumu) slot in both refs, dev+held-out (95-100% bootstraps) -> but only shows M99 is a closed one-sign mid-legend linker ('of'/'and' fit equally), partly built into the grammar's definition. Method recovers only owner/father/son-of/servant-of across known cultures; blind slots no better than chance (p=0.15). Post-hoc lead: closer behaves like a title or 'seal of' ownership marker on short legends (53% of 1-2 slot legends carry it). -> follow-up: red-team + preregistered closer=ownership test on fresh refs.
- 2026-11-15 cycle 4: redteam_rank DONE. Group test reproduces (S=3.09, p=0.001; 95% of re-splits) but rests on 1930s MD/Harappa measurements. M249 seals ~22-26% smaller holds there, independent sites -8% (n=14, n.s.) -> WEAKENED. M336 larger FAILS (all from carving variant W706 +64%; W705 -2%) -> size follows carving variant/workshop, not office. 10/76 common signs track size vs 0.8 expected; titles not special. No-animal seals smaller survives (-31%; indep. -17% p=0.06). Zebu larger weakened (33/39 from MD). Not promoted to README.
- 2026-11-15 cycle 4: copper_series DONE (prereg). Calendar-series H1 fails all 4 tests (37 legends, est. 65 types CI 45-140 > any cycle; Gini 0.55 vs <=0.27 for rotation; clusters not ring; numerals not positional) -> inconclusive leaning against (batch survival of ~4 could mimic). Tallies H2 inconclusive (no power). Amulets H3: only fixed text-picture pairing (93%); copper pictures don't follow seal emblem popularity (unicorn 78% of seals, 3% of copper) -> copper is its own emblem repertoire. Next: count types per find-spot lot.
- 2026-11-15 cycle 5: elamite_bridge DONE. No route: no object with Indus signs + readable LE/cuneiform; no LE text names Meluhha (45 texts). LE values secure only for royal names; critiques (Dahl 2023; Mäder). 34 Indus-related objects abroad in objects.csv; all Indus-inscribed ones are Indus-only; Gulf seal LEI 22 = Indus layout with LE name Zasiri (no Indus signs). Prereg tests: LE values on Fuls look-alikes 1 vs 3.4 chance (p=0.90); look-alikes syllable-like? p=0.099 corrected (n.s.). Human leads -> docs/HUMAN_LEADS.md.
- 2026-11-15 cycle 5: closer_ownership DONE (prereg). A: connective M99 = 'son of' FAILS without the grammar (grammar-free clustering never puts M99 nearest dumu, 0/48; one-sign slots match dumu 97% of the time by construction). Survives only: M99 is a mid-text linker (first 4%, last 1%, on 1-2 sign texts 1%). B: closer = ownership/title UNTESTABLE (planted control 25% vs 0.75 bar; kišib changes shape across periods; premise wrong). Closer gets MORE common in longer legends (opposite of OB kišib). Genre-alignment route CLOSED for slot meanings.
- 2026-11-15 cycle 5: m328_measure DONE (prereg; amendment A1 logged). 'Measure' reading DEAD: stroke count N before M328 does not track tablet size (rho -0.17, wrong direction), batch size (+0.08), or findspot (power >=0.98 for rho 0.3); distribution = fixed values not counts (AIC +203). N shifts with stratum/phase (p=0.005; N=4 dominates HARP Period 3) -> a 2/3/4 class drifting by period/batch. Shape leg: no power (CISI ~100 ppi; matcher failed positive control); vessel in H-180 B nearest globular jars, not M328. Human lead: hi-res M-478/479/480 B, H-180 B.
- 2026-11-15 cycle 5: sealing_hunt DONE. No non-cuneiform seal impression on any Meluhha tablet (12 sealed; 10 readable legends all ordinary cylinder legends; 7 images checked). Weak null: CDLI transliterations can't detect stamp seals (YBC 5447's Gulf stamp recorded as '(not given)', photo omits edges). Ur-Lamma 'son of Meluhha' receipts unpublished/unidentifiable (173 Ur-Lamma sealed-receipt texts checked). Open: CUSAS 40/2 1582 (P516366) and Nisaba 15 0371 (P453801), unread seals, no photos. Curator emails -> HUMAN_LEADS.
- 2026-11-15 cycle 5: self_label DONE (prereg). Signs that look like an object are NOT enriched on it (1/78 frozen pairs pass; rank 0.41-0.51 vs 0.50 random). Jar M342 is RARER on pottery (ICIT 70 vs 124). Lead: oval M373 (W790) on bangles 6/41 vs 0.45 (q=0.008, Harappa replicates 2/6) - thin (7 objects), could be a workshop mark. M169 on copper tablets = register word. -> freeze M373-bangle as new-finds prediction.
- 2026-11-15 cycle 5: naming_sim DONE (prereg; P1, P2 = outlier). NO real naming system (11 lists: Old English, Sanskrit, Chinese given, Greek, Ur III, Egyptian, Plains...) produces Indus core statistics: distance 1.57 dev / 2.59 held-out vs max 1.21 between real lists. Indus: standalone 0.91 (real 0-0.13, partly small inventory), polarization 0.14 (real 0.29-1.0; gap survives with Indus inventory, ~10 SD), both-positions 71% (real <=60%). Fixed order 91% is normal for compounds. Numeral formulas in 41% of texts vs <=2% of real names. => WEAKENS 'cores are compound personal names'; points to one shared vocabulary (epithets/titles/emblems/commodities) or a writing that hides slot structure. Generator simulation failed on real data (descriptive only). Next: same statistics on title, commodity, blazon, label corpora.
- 2026-11-15 cycle 5: cognate_decipher DONE -> route CLOSED. Word-level EM cognate model reproduces NeuroDecipher on Linear B+Greek cognate list (80-91% read) but with realistic related-language lexicons reads only 1-39%, flat with more text (Linear B+Homer 1-14%; planted Sanskrit+Pali 5-24%; planted Tamil+Malayalam 6-39%). Language picking can give significant WRONG answers (Pali ranks Sanskrit last). Minimal conditions: lexicon covering >=50% of word types with <=10% irregular edits, plus word division; no Indus candidate meets this. Indus not run (controls fail).
- 2026-11-15 cycle 5: half_life DONE (prereg). Core vs frame turnover equal (S=-0.034, p=0.75; strings p=0.93) -> name-core model neither supported nor damaged (periods last centuries; mild turnover undetectable). POSITIVE (needs red-team): relative chronology at Harappa - per-sign early/late shifts agree between HARP 3B<3B/C<3C and Vats depth tertiles (rho=0.48, 53 signs, p=0.002; holds without shared texts 0.45). Barely carries to Mohenjo-daro (0.15-0.25). Late: M127, M387, M197, M341, M72, M293; early: M12, M375, M205, M347. No single datable sign innovation (0/302 q<0.05). Reverses context Q5 'no change over time'.
- 2026-11-15 cycle 5: roof_context DONE (prereg). Roof is NOT 'house of X': roofed signs rarer on sealings (OR 0.25), no citadel enrichment (power 0.96-0.99 for 3x). ~85% of roofed tokens = roof fish M65 (mostly M65 M59) -> at most a fish-block opener variant. All 7 open leads frozen as hashed predictions (docs/prereg/2026-11-15_leads_predictions.md; scorer experiments/new_finds/score_leads.py). W790 bangle sign = M373/M374 oval (CISI photos).
- 2026-11-15 cycle 5: numeral_class DONE (prereg) -> NO WIN, line closed. No reference class (commodity counts, months, dates, regnal years, name numerals, Rigveda numbers, generic decay) fits; leader changes per site/object; all fail predictive checks. Indus 12 is 17.5x as common as 9-10 (refs 0-1.1x); 7 spike mostly from fixed formulas short7+M194/M197. Best description: a few fixed number words + small decaying count tail + 12 as ceiling sign. Lead (tiny n): 8/32 adjacent numeral pairs are 1+12 -> numbers >12 written 12+n?
- 2026-11-15 cycle 5: core_genre DONE. naming_sim outlier claim WEAKENED: it needs both grammar-defined cores AND real name elements kept at their own inventory. Mapping real names onto ~286 signs (Indus Zipf) removes the polarization/both-position gaps (Sanskrit 0.16/0.71, Chinese 0.12/0.73 vs Indus 0.14/0.71); grammar-free cores drop Indus standalone 0.91->0.62. Both together: Indus typical. Syllable attack fails. Numerals 41% = label-like (cuneiform tags 38%, Linear B entries 50%, blazons 63%; seal legends <1%). Part B (29 systems, prereg): no genre singled out; codes never nearer than names. Lead: Linear B entry lines nearest large system in grammar-free comparison (0.30). => At ~300 signs these statistics can't tell names from labels.
- 2026-11-15 cycle 5: redteam_chrono DONE -> P3 WEAKENED. Reproduces (rho 0.474, p=0.001) but 40% of units are text families shared by both excavations; without near-copy families rho 0.27 (p=0.06). Within object type n.s. (low power); common signs show nothing (-0.04); no carry-over to other sites (pooled p=0.48). Survives only as a weak chronology of TEXT FAMILIES at Harappa (families' HARP vs Vats dates rho 0.27, p=0.02). No single sign marker survives (best q=0.25). Not promoted to README.
- 2026-11-15 cycle 6: potters_marks DONE (prereg; amendment A1). Jar closer M342 and M347 have Early Harappan ancestors (Harappa Periods 1-2 post-firing graffiti per Kenoyer 2020; M342-M347 pair in Period 2; M342 main sign at Balakot I) - post-firing => owner/user marks. Openers M267/M391 have none. Frame vs core precursor rate inconclusive (OR 1.26, power 33%); vessel restriction not supported (Sarai Khola 32 marks, low power); Mature vessel form not recorded in ICIT. Human lead: Kenoyer & Meadow Harappa sherd database (1,218 marked sherds with vessel forms).
- 2026-11-15 cycle 6: protocuneiform DONE (prereg 0/5 pass) -> route CLOSED. Look-alikes of PC commodity signs follow numerals LESS often; office look-alikes in final slots n.s. after Holm; PC/PE counted-rate and header-rate don't track Indus roles. Indus signs resemble each other more than any PC/PE sign; matches are universal simple shapes. Strong systematic carry-over excluded (power 0.92-0.94); borrowing of a few signs not excluded.
- 2026-11-15 cycle 6: numeral_grammar DONE (prereg) -> clear NEGATIVE, arithmetic route CLOSED. 12-sign is not a unit: base-12/8-16/10 models all lose to plain tally on held-out (log10 LR -27 to -64; power 1.00), at all 4 replication units. Neighbours of 12 are tall strokes (other class); short+short pairs a single sign could write exist (1+4, 3+3) -> two numbers side by side, not sums. 1+12 lead came from 3 text families. No number-unit-commodity slot. '12+12' (M121 M121, Wells W056) may be one ~24-stroke block (CISI K-69). Corrections: M122 = bracketed 12, M113 = bracketed 7.
- 2026-11-15 cycle 6: tablet_archives DONE (prereg 0/5) -> CLOSED. Tall-stroke tiers 2/3/4 on Harappa docket tablets (386 tablets, 296 copy groups) are not allocation tiers: no stable tier mix per deposit (p=0.83, power 0.98), no copies-vs-tier gradient (wrong sign), obverse doesn't predict tier (26 obverse texts carry 2-3 tiers; W176 W740 W400 has all three), no replication across mounds. Reading: a formula variant drifting by period/mound. Lot-level re-run needs CISI 3.1 data list (pp. 423-441).
- 2026-11-15 cycle 6: magnitude DONE (prereg; amendment logged). UNTESTABLE, not refuted: reports lack per-object measurements. Tools: 3 masses (chemically reduced, Mackay), lengths n=9 rho -0.33 n.s.; pottery 0 (sherds); bangles 0 (only class range); rods n=13 rho -0.50 (power 0.15). Text-object linking works exactly (ICIT dims copied from reports). Mackay himself proposed this test (1938). Lead: two rods with same 5-sign text, 77.5 vs 78.0 mm (4% chance, n=1 pair). Needs ~40 objects in one class: museum masses, Kenoyer bangle table, HARP sherd DB.
- 2026-11-15 cycle 6: sealing_function DONE (prereg; 1 amendment). Door-peg title test UNTESTABLE (Lothal only: 9 peg sealings, 3 legible, none with a title; power 0.004-0.012; would need 40-80 inscribed door sealings). Titles on fixed closures 1/19 vs containers 5/36 (opposite of storeroom authority). Co-sealing: titles on multi-impression sealings 12/22 vs 7.5 (p=0.024, misses bar, M77 doesn't replicate); no countersignature pattern. Post-hoc M347 multi-impression lead not replicated. Papers blocked for automated download (list in RESULTS.md).
- 2026-11-15 cycle 6: assemblage DONE (prereg). No sign tied to a craft at 2 sites (0/49 primary, 0/193 with seals) but power ~0-4.5% -> INCONCLUSIVE (data limit: only 104 craft-coded units hold text; ~700 Harappa E/ET tablets lack craft coding). M197 near weights and M1 in storage both artefacts (find-density; one Lothal seal). Needs HARP trench craft evidence (Meadow & Kenoyer, Miller 1999, CISI 3.1 lot list), Rao's Lothal workshop loci, Marshall/Mackay room findspots.
- 2026-11-15 cycle 6: NEGATIVE_ATLAS.md (62 routes, 26 red-team reversals) and PREDICTION_REGISTRY.md (31 forward predictions; 180 indexed) written. Hash audit: signlist_robustness prereg changed after hashing with NO amendment logged -> its verdicts are flagged lower-trust until re-checked; 5 cycle-3 preregs + new_finds/score.py were never hashed -> hashed late today (marked LATE-HASH). Rule going forward: every prereg edit after hashing needs a logged amendment.
- 2026-11-15 cycle 6: assemblage/sealing/magnitude/tablet tests mostly UNTESTABLE for lack of object-level data; the browser extension not connected, so blocked sources (harappa.com, CISI 3, papers) can't be fetched.
- 2026-11-15 cycle 6: carver_hands DONE (prereg 4/4 null; amendment A1). Seals alike in animal carving don't share frame (or core) more than others (frame within/between ratio <=1.01-1.11 upper bound; 20% group-specific closer detectable at 92-100%). CISI photos ~8 px/mm: features identify objects (impression finds own seal at median rank 3/418) but no real clusters (silhouette 0.04-0.05) -> no 'hands' at this resolution. Needs >=30 px/mm (1200 dpi rescans/RTI), seal-sealing ground truth, CISI vol 3.

### Cycle 7 (2026-11-14)
- scene_text (R3, M328 x offering scenes): UNTESTABLE. Blind 2-rater coding of 1,120 CISI face crops (~100 ppi); 1 offering-scene type (H-180, no cup), power 0. No rater saw any vessel; kneeling figures on M-478/479/480 B and H-177 B missed. Exploratory 4,080/5,780 element x sign tests: 0 at q<0.05. Weak lead W621=M242 on MD scene seals (5 types vs 0.40, q=0.20; not independent of logograms; 0/8 uncoded scene seals). Added to prediction registry as a frozen watch item, not a claim. Needs hi-res M-478/479/480 B, H-177 B, H-180 B and CISI vol 3 scene tablets (HUMAN_LEADS).
- Launched closing sprint S1 firing_stage, S2 bangle_oval, S3+S4 identifiers.
- bangle_oval (S2): UNTESTABLE. 0 independent bangle texts exist in reachable data (all ~22-23 published stoneware bangles already in ICIT; H-1008 has no oval). Power: ~19 new bangles needed at 15% true rate. Prereg hashed; lead L2 stays frozen for future finds. Descriptive: all 5 MD oval bangles from 1983-85 surface collection (p=0.15). Needs HARP bangle list or Fuls 2023 catalogue.
- Launched release_freeze: reproducibility run of all scripts + citable v1.0 release bundle (does not reduce intensity).
- firing_stage (S1): UNDERPOWERED. 650 inscribed vessels, only 36 with an object-level firing stage; 535 ICIT graffiti unrecorded. P1 FAIL at 6% power (held-out 1/16 vs 5/111); P2 inconclusive (10 painted texts); form test FAIL p=0.08 (confounded with stamping). Post hoc, not blind: painted pots carry opener-type signs standing alone (M391 4/25 vs 7/384, p=0.003 uncorrected, 3 of 4 from Kutch); jar M342 nearly absent on painted (1/25 vs 70/384 graffiti) -> jar is not a potter's sign. Registered as a forward prediction. Unlock: Kenoyer & Meadow sherd DB (1,218 marked sherds with firing stage + form).
- identifiers (S3+S4): MIXED. Seal texts open-ended: new-text rate 93-97% per site, Chao1 10-20x observed, as unique as Ur III seal legends at n=100; estimator calibrated out of sample for seals (7/8 cells). But repeats (181/1,560 seals, 68 texts) are short and cross-site at random (ratio 0.89 vs Ur III 0.18) -> prereg 'identifier' locality prediction REFUTED. Cores new 91-92% vs Ur III names 54-75% (exploratory). Moulded tablets are batch-local, not a closed list. S4: no repulsion (z=-1.1, Holm p=0.53); tablet control clusters (p=0.001); strong repulsion excluded (power 0.83-1.0), mild not. Reading: shared vocabulary combined into mostly unique, not deliberately distinct texts + a short cross-site formula layer. RED-TEAM launched on the cross-site formula layer (chance collisions of short texts?).
- release_freeze: 51 headline scripts re-run: 36 exact, 13 within resampling noise, 2 differ (wave-1 scripts now default to split v2; reproduce exactly on v1). 25 skipped (network/raters/CPU). README Gulf all-tests q now stated as 0.02-0.09 (hash-seed dependent; confirmatory q<0.005 holds). Prereg hashes 161/174 match; signlist_robustness changed unlogged (already flagged); 4 amendments added without re-hash (pre-amendment text matches). build.py splits_v2 was hash-seed dependent: fixed tie-break (sorted) and build.py now keeps the committed frozen splits_v2.json (sha256 7a2bd876...) unless --force-split. Ledger 654 rows. Files: docs/REPRO_REPORT.md, scripts/reproduce.sh, requirements.txt, CITATION.cff, RELEASE_NOTES_v1.0.md. Release v1.0 bundle ready.
- redteam_identifiers: C1 'cross-site short formula layer' FAILS: bigram null expects 151 [129-174] seals with repeated 1-3 sign text, observed 145 (p=0.71); cross-site spread 0.66 vs null 0.74; 0.89 vs 0.18 contrast was a length artefact (<=7 signs: Indus 0.51 vs Ur III 0.53). Only 4-5 sign repeats exceed chance (34 vs 8, p=0.002) and they are LOCAL like Ur III (0.18). C2 cores more novel than names: FAILS as stated (built the same way, Ur III cores are more novel, 0.96-0.995 vs 0.91-0.92); narrow version survives (vs single Ur III names of 2-4 signs: 0.75-0.99 vs 0.39-0.59, inventory-matched). C3 no-repulsion: UNINFORMATIVE (power 0.03-0.07 for small contemporary sets; Ur III real identifiers cluster, z -9 to -15). Net: seal texts open-ended and unique; longer repeats are local (re-cut / same holder?); no formula layer.
- site_signal (T5): INCONCLUSIVE by prereg rule (open-slot power 0.12), but whole-text MD vs Harappa AUC 0.49 (p=0.61, n=621 unique seals) with planted 20-sign local stock caught 92% -> a large city-specific sign stock is EXCLUDED. 4-site balanced acc 0.24 vs 0.25. Time beats place (early vs late MD AUC 0.61, p=0.02). Exploratory closer hint (W405, W154/W806 Harappa carving habit) vanishes after allograph merge. One pan-Indus sign pool; argues against local name stocks (cf. personal-name readings) unless names drew on a shared pool.
- slot_novelty (T2+T3): name-plus-title prediction FAILS. Hapax share P: opener 0.49, medial 0.44, closer 0.32 (held-out 276); top slot share 0.39 < 0.50 bar -> two open slots (opener + medial), closer least open (passes 1.5 bar on MD 1.56 and new sites 1.70, not primary 1.39). Medial novelty = recombined common signs (56%); opener/closer novelty leans on rare signs. Ur III control recovers closed slot 50/50. T3 opener-closer MI beyond bigrams: MD +0.007 bits (p=0.35), strong templates refuted (power 0.94 at 0.5); Harappa no power; caveat: Ur III also shows no excess. Fits 'shared vocabulary recombined', not name+title.
- space_and_sealing (T4+T6): NO ANCHOR. T4: 87.5% of square steatite seals have dims (952 texts); length +1.05 signs per area doubling (p=1e-4). Small seals drop connective M99 first (Holm p=0.016), keep non-jar closers (p=0.004) and post-closers; replication FAILS (rho 0.31 / 0.60). Short texts are ordered subsets of longer ones (51% vs 35.5% null, p=0.001) but containment does not depend on area (p=0.11). T6: 127 sealing vs 1,426 seal texts: no closer enriched on sealings (Holm p=1; power ~0.7 for 2x); connective OR 1.82 (Holm 0.067). Die survival ~0.3%: excavated seals are almost never the dies of surviving sealings.
- local_repeats: premise half wrong. 15 repeated 4+ sign texts on 36 seals: NOT local (43% same-site pairs vs 45% random; ratio 1.10; red-team 0.18 was a small-n artefact) -> withdraw 're-cut seals like Ur III'. ~40% of the excess is one cross-site formula: opener M267/M391 + M99 + 3/4/6 strokes + M161 (14 objects, 5 sites, null 0.15; only the numeral varies). Remaining 20 objects still exceed chance (7.5 exp, p=0.002). Explanations: duplication no; re-cut partly (size closer than random p=0.015); office untestable; workshop partly (emblem match p=0.0002). 'Texts grow never shrink' (6/15 have a +1-sign longer text at same site vs 8/1,017 singletons, p=9e-9). RED-TEAM launched on the numeral formula and the growth claim.
- line_breaks (E1): UNTESTABLE, power gate failed (74 usable two-line wraps in M77, ~113 with ICIT vs 150 needed; power 0.77 bigram / 0.51 slot rule). Many '|' breaks are editorial/layout, not wraps: 39/117 end in a one-sign line (M242, M374 never in single-line text, M393, M93); line 1 not filled to capacity (43rd percentile). Side note: M242 and M374 behave as detached second-line signs (cf. scene_text W621=M242, bangle oval M373/M374). Unlock: CISI vol 3 / Fuls 2023 layout recoded from photos.
- detached_signs: detachment REAL (M242 alone 8/22 vs 0.11, p=7e-14; replicates held-out p=8e-9 and ICIT-only p=4e-4 for M242, M374, M393) but they are NOT a class apart: all on the last line; inline M242 is text-final 11/14 (p=6e-8) -> a closing sign given its own line. Covariate test with earlier-lead objects removed: 0/6, power 0.01-0.32, inconclusive. Scene/bangle links reappear only with overlapping objects (not new evidence).
- redteam_local_repeats: R1 numeral formula WEAKENED: real (14 obs vs <=1.14 under any null) but NOT NEW: it is the known M162 count frame (Wells W390 lumps M161/M162/M169; M77 has M162 13/16, M169 3); already in shaunmortal STATE.md:336 and pair_numeral_long. 'Other 20 exceed chance' FAILS (trigram 18.6 exp, p=0.42). R2a 'texts grow' survives smaller (6 vs 1.8-3.1, p=0.005 trigram / 0.07 bigram); 'never shrink' weak. R2b 'not local' -> 'not shown local'; without the formula, repeats lean local (0.67 vs 0.45, p=0.087). Lesson: Wells W390 lumps five Mahadevan signs - check W-lumping before any W-based claim.
- direction_time_animal: no new effect. E2 reversed direction: gate FAILED (0 independently coded; proxy 31 < 100; 88% of L-R texts carry an editor-usable cue) -> needs photo-based direction coding. E3 slot x time: INCONCLUSIVE by frozen rule (prereg plants too weak, power 0.00 - design flaw); S_oc=-0.098, p=0.46; exploratory strong plant power 1.0 -> strong opener turnover excluded; closes half_life's frame-cancellation gap. E4 animal-less seals: +0.81 signs at matched area (p=0.0005, fits free space), role mix same (p=0.10), held-out AUC 0.57 (Holm 0.17); closer-type compensation excluded (power 0.85-0.98), opener-type not (0.50-0.72); numerals +2.7 pts lead only.
- grammar (synthesis): NOT formally validated. Held-out 441 texts: bigram 5.49 bits/sign < grammar 5.79 < shuffled 6.25 < unigram 6.29 < position-only 6.38; fails 'beat bigram' (BIC favours grammar, AIC bigram). Restoration top-5: grammar 0.35, bigram 0.48. Transfer OK vs position-only. Gulf negative control PASSES (1.80 bits worse, p=1e-4, n=18; shape alone 0.18). Ur III positive control partial (slot NMI 0.567 > shuffles; 'servant of' not isolated) -> fail. Stable classes: opener 10, connective M99/M123, medial 85, closer 7. README updated (grammar + 'what seal texts are' paragraphs). docs/GRAMMAR.md + restore.py delivered.
- old_registers: DATA ACQUIRED. archive.org public-domain Mackay 1938 (695 rows, good OCR), Vats 1940 (649, good), Mackay 1943 (91, good), Marshall 1931 (376, poor) + CISI basic-data tables (2,282). 1,524 distinct M77 texts linked (MD 924/1,540, Harappa 552/985, Chanhu-daro 48/66), 590 ICIT. Links verified (seq sim 364/490 vs 21/1,984 random; depth agrees 506/515 Mackay, 486/524 Vats). New: decimal depth 904 objects, dims 912, house/room findspot 640 MD seals, field nos ~1,570. experiments/old_registers/registers.csv. Launched re-runs: reg_chrono (depth-stratified sign turnover within MD and Harappa), reg_findspot (house/room co-location: shared signs/texts among seals of one house; office test for repeated texts), reg_size (independent replication of T4 omission order on register dimensions).
- reg_size: T4 REPLICATES by frozen rule on 138 new register texts (power 0.45): length +1.14 signs/doubling; non-jar closers hold share (Holm 0.019), post-closers (0.08); rank rho with T4 0.79 (p=0.011). Connective M99 effect does NOT replicate (+0.002, p=0.41). Caveats: same 1930s measurers (ICIT dims = register inches converted); strict non-near-copy subset rho 0.02 (no power). RED-TEAM launched: is 'closers hold share' a mechanical artefact of one obligatory closer per text (share of a 1-per-text element rises as texts shorten)?
- reg_findspot: F1 no household/office signature: 0/8 (same opener 4.0% vs 3.0%, p=0.46; closers 12.3% vs 13.0%); strong house signature excluded (power 0.90-1.0); no distinctness. F2 repeated texts (48 pairs) neither co-located (same block 3 vs 2.1) nor contemporary (depth gap 5.7 vs 5.9 ft). F3 ONLY ticked fish clusters by block (p=0.0007, q=0.007; house 12/V has 4/21; blocks 1+7 have 1/151; survives dropping 12/V p=0.018 exploratory; plain fish don't cluster). First text x findspot link at room resolution. RED-TEAM launched (block size, depth/period confound, one-batch carving, multiple testing scope).
- reg_chrono: INCONCLUSIVE. Harappa sign use x depth p=0.029 (0.057 corrected), seals only (p=0.006); MD p=0.087, vanishes with Mackay blocks as areas. Power 0.92-0.94 -> broad strong change excluded. Per-sign trends not shared across cities (rho 0.13). Opener test blind (planted caught 0-10%). M162 count frame earlier at Harappa (p=0.008, corr 0.062). Ticked fish untestable (too few). Exploratory: texts slightly longer in shallower levels (p=0.008). README chronology line updated.
- redteam_size: omission-order claim FAILS (A1): a keep-all-closers + random-deletion null reproduces closer slopes exactly (obs -0.0212 vs null -0.0212, p=0.998; new seals p=0.43); beyond-null order rho 0.52 (p=0.098). Real residue: texts carry ~one closer regardless of length (random-deletion null p=0.001/0.008); jar sits between closers and rest. A2: 41/138 'new' reg_size texts are T4 seals counted twice (register-ICIT link gap); family resampling median rho 0.63. A3 confounds survive. Net: no graded omission order; 'one closer per text' only. Lesson: share-of-obligatory-element slopes need a keep-obligatory null.
- redteam_fish_block: WEAKENED (not artefact). Survives depth control (fish don't trend with depth; depth strata/spline p=0.0007-0.003), carver/batch (no near-copies; 19 families p=0.0056), leave-one-out (worst p=0.015-0.018), OCR, alt stats (7/8), coding (Wells agrees 97%, p=0.03). Fails multiplicity over all 163 reg_findspot tests (q=0.114; 0.015 over 21 confirmatory) and replication (MD outside Mackay register p=0.31, power 0.44 for block-size cluster; Harappa/Chanhu untestable). Status: frozen lead in PREDICTION_REGISTRY. Launched fish_marshall: replication on Marshall 1931 HR/VS/DK findspots via targeted re-reading of register pages.
- open_journals: little usable. ASI Kalibangan report Part II (2020): 34 inscribed objects with trench/level/form (12 link to ICIT by excavation no.; 22 unmatched, readings 'needs human'). 0 eligible new bangles (K-445 already in ICIT), 0 readable new texts, 1 pre-firing mark (not a script sign). Ancient Pakistan reachable over http (Gandi Umar Khan seal, broken text; Rehman Dheri 314 early marks, no firing stage). Heritage journal 403/503; Kalibangan Part I (pottery graffiti) not hosted. Launched reg_harappa: Vats 1940 mound/trench findspots -> replicate F1 (household signature) and F3 (class x locus) at Harappa.
- reg_harappa: 'no household signature' REPLICATES at Harappa (295 objects with square from Vats narrative find lists, 287 families): F1 0/8 (opener 1.7% vs 1.4%, p=0.56; closer 9.5% vs 11.4%); half-family signature excluded (power 0.90-1.0). F3 0/16 (q>=0.64): numerals and jar real nulls (power 1.0 for 3x), M99 weaker; titles, M391, M162 inconclusive. Ticked fish untestable (3/287 families). Two-city result: seal texts carry no household/office signature at square/house level.
- fish_marshall: INCONCLUSIVE (p=0.88, power 0/200: 6 ticked fish in 165 seals, each in a different block; depth bands leave the shuffle no room). Marshall register fully transcribed (560 rows; depth matches M77 450/450). Hints: areas p=0.093 (VS 5/69). Ticked-fish block lead stays a frozen prediction; needs HARP-scale findspots.
- cycle 10 plan: in-hand routes exhausted for now (Fable plans 4-6 concur). Launched consolidation (update NEGATIVE_ATLAS, PREDICTION_REGISTRY, RELEASE_NOTES to v1.1 with cycles 7-10) and outreach drafts (docs/outreach/: emails to Kenoyer/Meadow (HARP), curators (Meluhha tablets, BM 120573, Louvre Sb 9382), Fuls (corpus/catalogue) - drafts only, NOT sent).
- outreach drafts written (docs/outreach/, 8 files, NOT sent). Meadow-death claim unverified (obituary URL 403): flagged in draft 01 and outreach README.
- consolidation v1.1 done: NEGATIVE_ATLAS 80 entries/36 reversals, registry 38 forward/256 retrospective, RELEASE_NOTES_v1.1.md, CITATION 1.1; README contradictions (#9 classes, #10 'name core', time AUC, repo/rebuild) fixed.
- 2026-11-17 plate_corpus gate (prereg docs/prereg/plate_corpus.md): FAIL. Public archive.org plate scans give median 18.5 px/mm (2.5x CISI; FEM/EH/CE pass 12, MIC 10.6, none reach 30), but blind agent readers match M77 sign counts in 21/40 readings (52.5%, bar 90%) and agree on layout in 7/20 (bar 85%); sign match 23%. Readers are the bottleneck (same count rate on CISI crops; 9/16 on clean FEM); EH/CE halftones also poor. Possible coverage 1,236 distinct M77 texts (FEM+EH+CE). Next: calibrate readers on M77 segmentation, then re-gate. experiments/plate_corpus/RESULTS.md
- 2026-11-17 plate_corpus v2: gate-1 px/mm was nominal. All four gate-1 uploads (and IGNCA 27263, FEM _191_N) are 3-6x pixel-replicated enlargements; true median 3.6 px/mm (FEM 3.3, EH 3.9, CE 5.5, MIC 3.1), below CISI. No greyscale upload of any volume reaches 12 (best: CE nufj <= 10.1, MIC 1973 reprint <= 5.4); the full-geometry DLI uploads are 1-bit (the FEM one comes from the same master as IGNCA 9954). All 4 volumes dropped, no second gate, no readers. "Readers are the bottleneck" withdrawn; FEM 288 CISI pair was a different seal. Next: ask IGNCA for masters; reader gate on CISI crops. experiments/plate_corpus/RESULTS_v2.md
- 2026-11-17 goal test changed (owner approved the #27 assumption audit). Old checkable form: "10 signs with sound values that beat chance on our bench". New: sound values count only if (a) they are supported by an anchor outside the texts (a name tied to an object, a bilingual, or independently fixed sign values) and (b) they correctly predict texts they were not fitted to, under a pre-registered test, and they survive an independent red team. Our bench alone can refute a key but cannot confirm one. Why: our own results show a text-internal score cannot certify a correct key at Indus size. In decipherability a mostly wrong key outscores the true key in 88-100% of simulated runs, and in bench_pierson a correctly planted Tamil key scored only p=0.28. So the old test could be failed by the right answer and passed by a wrong one. The headline goal (decipher the Indus script by 2027) is unchanged. README findings #1-#4, #7, #9-#11 reworded the same day as ASSUMPTIONS.md proposed; numbers unchanged.
- 2026-11-17 owner SENT the outreach emails in docs/outreach/ (Kenoyer/HARP, British Museum BM 120573, Louvre Sb 9382, Owen/Meluhha tablets, Fuls corpus, CISI vol 3). Waiting on replies; these are the main route to an outside anchor. harappa.com pull delegated to a Codex child (experiments/harappa_com/).
- 2026-11-17 harappa_com DONE (Codex; experiments/harappa_com/RESULTS.md). All PARTIAL. (1) No hi-res offering-scene tablets online: best are CISI 1 scans at 201-371 px across each face (rarebooksocietyofindia + IGNCA mirror, same bytes); the 2,184x662 lead was a drawing composite, not H95-2487. M328 vessel test stays blocked on museum imaging. (2) Bangles: 0 new texts, 0 individual diameters (stoneware_bangles.pdf is Vidale, not a Kenoyer catalogue; next lead Franke-Vogt 'Inscribed Bangles'). (3) Sherds: Kenoyer 2020 gives 1,218 by period and pre/post firing for 247 early sherds only; no per-sherd register public. (4) 16 photographed objects, 5 dated post-2018. Tables added to datasets/open/.
- 2026-11-17 source_sweep DONE (experiments/source_sweep/RESULTS.md). NO ANCHOR. Bangles: only 1 inscribed bangle text surely not in ICIT (MD DK-M 83-615, three strokes; Franke 1984 p.123), 3 unsure; bangle_oval test stays blocked (needs >=10/19). Recovered outer/inner diameters for 19 bangles (inner 49-60 mm) from Franke 1984 scans; Franke's fn.26 'inner/outer' is reversed. ICIT vs Franke disagree on HR-E 83-621, 83-628, 83-626 readings (check CISI photos). Franke-Vogt 1992 'Inscribed bangles' not openly available. Objects 2015-2026: none truly new; Kalba 2023 Gulf seal, Dahwa ring, Al-Moyassar prism carry no signs. CISI 3.3 Desset 2022: no Indus-sign objects; Gulf material deferred to CISI 3.4. Leads: Altyn-depe Alt-49, Mery 2000 Oman jar sherds, UAQ seal (press only), Rakhigarhi 2023 seal (secondary mention).
- 2026-11-18 name_anchors DONE (prereg name_anchors; experiments/name_anchors/RESULTS.md). Anchors work as a TEST only with the right language: m*=1 name-text pair with the true lexicon (power .87), 2 with true phonotactics; under a wrong language power stays .27-.40 up to 10 pairs (m* none) and anchors do not unlock other signs (acc .08-.11). Per frozen anchor_objects rule, any anchor-grade object => 'anchor recorded, not yet testable'. Next idea (not preregistered): use 1-3 anchors to discriminate pre-named candidate languages; needs a planted-language-ID power test first.
- 2026-11-18 language_id (#32) DONE: NOT FEASIBLE by prereg. Anchors pick the exact language among 5 (m=1 .83, m>=2 1.00) but a RELATIVE only .50/.58/.67 (bar .80 at m<=2); no amendment to anchor_objects. Exploratory: close relative (Malayalam for Tamil) works (2/3,3/3,3/3), distant (Estonian for Finnish) does not; suggests testing reconstructed proto-lexicons (e.g. DEDR Proto-Dravidian) rather than modern stand-ins.
- 2026-11-18 outreach round 2 SENT (AgentMail, personal account): Parpola (CISI 3.4 Gulf entries), Laursen via Moesgaard info (completeness of foreign seal list), Steinkeller (Irisagrig Meluhhan seal impressions), Sproat (red team invitation), Rajan & Sivanantham via TN Archaeology (sherd photos for tn_brahmi_graffiti). Drafts and message IDs in docs/outreach/round2/ (private).
- 2026-11-18 REPLY Kenoyer (HARP): he has an Excel spreadsheet with the inscribed-object / marked-sherd information (incl. pre/post-firing), needs to double-check before sharing; busy teaching; asked to be reminded late December or after the new year. Follow-up due ~2027-01-05. Unblocks firing_stage, tablet_archives, magnitude, reg_findspot preregs.
- 2026-11-18 outreach round 3 SENT 03:36Z: Desset (Susa text O, LE objects with Indus signs), Pittman (Konar Sandal sealings), ASI/Tripathi (bench for conference readings; new inscriptions; CISI 3 access), Franke (Inscribed bangles 1992 copy; address may be stale). Held (not needed now): Rao, Barjamovic, Mukhopadhyay. Drafts and message IDs in docs/outreach/round3/ (private).
- 2026-11-17 bench_restoration DONE (prereg bench_restoration; experiments/bench_restoration/RESULTS.md). IIT Hyderabad masked-sign release (Zenodo 24164070) rebuilds within 0.5 pts, but 36% of its test texts (107/296) have a near-copy in training. On clean texts the transformer (28.5% Hit@1) ties a plain trigram (29.8%; diff -1.4, CI -4.0 to +1.3). Neural restoration adds nothing at this corpus size. Authors emailed 2026-11-18 (Somala, from the Oncourse AgentMail inbox).
- 2026-11-18 audit_followups DONE (experiments/audit_followups/RESULTS.md). Codes pass the order test as well as Indus (weather 0.98, chess 0.63, emoji 0.60, blazons 0.49 vs Indus 0.40): #1 shows fixed order, not language. M77 vs ICIT disagree on 19.4% of 469 matched texts (CI 17.4-21.4). Ticked fish final on single-line texts 9/16 vs 2% (p=0.006). README #1 reworded.
- 2026-11-18 overnight directions launched (Opus agents, one compute slot via board/run.sh): N1 seal_fate (Proskouriakoff: does a seal's fate track its signs), N2 genres_scratch (text genres found blind, checked on known-answer corpora), N3 consensus_corpus (M77+ICIT consensus at the real error rate; rerun 9 headline tests), N4 signlist_shape (true inventory nearer 400 or 700). Partial at 06:45Z: N2 bigram-mixture and formula models FAIL the known-answer check (miss cuneiform genres), so Indus "one genre" is uninformative so far; N3 sign-linked disagreement 11.0% on 2,741 texts (lower bound); N4 shape+context merges precision 0.70 on known answer (bar 0.80).
- 2026-11-18 ledger merged: experiments/ledger/merge_rows.py appends every experiments/*/ledger_rows.csv row and recomputes q over the whole ledger (163 rows added, 1,014 total; 689 older rows had blank q). Four confirmatory rows move from q_global 0.035 to 0.055 (st_allo1, rt_reg3, rt_dir3, lg_p1c); each README finding they support (6, 7) keeps other rows that pass. No README change.
- 2026-11-18 News thumbnails redrawn in the landing style (site/thumbs/make_news_thumbs.py; carved objects with real sign drawings). Outreach round 4: Yadav sent; Kalyanaraman and Grasa queued for 2026-11-19 03:00Z (AgentMail recipient limit).
- 2026-11-18 N1 seal_fate DONE (prereg; experiments/seal_fate/RESULTS.md; board #33 mixed). Mostly NEGATIVE: Mohenjo-daro street vs room seals have the same sign mix (p=0.33, power 0.82-1.0 for 1.5x) and length (4.83 vs 4.85); Harappa broken seals match random fragments (p=0.34). LEAD: 34 MD seals with a "?" dimension carry 1.7x closers (18% vs 10%, mostly jar; p=0.0044, corr 0.018) but fail the pre-registered Harappa replication (0/4); likely mechanical (broken seals keep the text end). Most fates (burnt, cut, hoard, burial, gateway) untestable: 0-10 cases each in the 1930s tables. Red team #37 running (experiments/redteam_seal_fate).
- 2026-11-18 N3 consensus_corpus DONE (prereg; experiments/consensus_corpus/RESULTS.md, CONCORDANCE.md). About a third of the old 19.4% edition disagreement was our own M77-to-Wells mapping (plain fish cross-wired M65/67/70/72; M389=W806; doubled M77 signs = one Wells sign). Corrected disagreement 12.9% of signs (CI 11.1-14.9) on 469 register-linked objects. All nine headline findings hold on the 2,065-text consensus corpus, on Wells/Fuls readings of 3,210 objects, and under noise copying the measured error pattern. Caveats: #7 cannot be checked in both editions (8 lines); #10b passes 9/10 at 1x error, 3/5 at 1.5x; #3 only just clears (p=0.039). 99 ledger rows merged (1,116 total; no q_global changes). README/ASSUMPTIONS wording change HELD until red team R38 (experiments/redteam_consensus) reports.
- 2026-11-18 R37 red team of the seal_fate closer lead DONE (prereg; experiments/redteam_seal_fate; board negative). WEAKENED to near-failure: against intact texts truncated at Harappa's break rates the closer excess drops 1.97x -> 1.37x (p=0.049); per-seal break-matched 1.26x (p=0.081); length-matched 1.18x (p=0.30). The "?" seals are short (3.9 vs 4.9 signs) and mostly broken (20/34 break-marked vs 85/574, OR 8.2); all 34 "?" are real in the book. Power 0.98, size 0.054. Leftover: jar sign M342 ~1.5x under every null (corrected p 0.06), needs fresh prereg on other sites. H2 (seal fate <-> text) CLOSED. 5 ledger rows merged (1,121). News item updated.
- 2026-11-18 N2 genres_scratch DONE (prereg + amendment A1; board #34 untestable). UNDETERMINED: four unsupervised models (bigram mixture, HMM mixture, formula, topic) all pick K=1 on M77 and ICIT. Known answers: HMM recovers cuneiform genres (K=5, ARI 0.65) but nothing finds Latin genres; topic model picks K=1 everywhere; smoothed bigram mixture and formula model split one-model synthetic corpora 5/5 (unusable). Power: method finds 1.15 bits/text, misses 0.35-0.44; real Indus object type carries only 0.15 bits, so "no genres" cannot be claimed. Indus texts do NOT split into types as distinct as Mesopotamian seal/tag/brick. Leads (ungated, ~10 tests): forced HMM K=4 predicts object type ~0.04 bits (p=0.0005, holds given site+length); round seals (home and Gulf) fall into a short numeral-opening type (18/36 vs 24% square, p=0.0002; formula model agrees), only 3/36 carry the long standard opener -> supports #22/#23/#25 as a round-seal format, not foreign names. Note: near-copy rule chains 571 dev texts into one family (skews folds). Next: HMM detection floor at ~2,300 texts (thin cuneiform to 0.15-0.4 bits) to close the route with a number; prereg round-seal format test. 5 ledger rows merged (1,126).
- 2026-11-18 N4 signlist_shape DONE (prereg; board #36). Pre-registered shape+context merging FAILS its known-answer bar (planted Indus variants precision 0.70 < 0.80; real CDLI proto-cuneiform/Proto-Elamite variants 0.20-0.43). Context alone ~1% correct and hurts held-out (confirms NEGATIVE_ATLAS 7.7). Shape alone 0.39-0.60 (PC) / 0.86-0.88 (PE), improves held-out in 3/4 corpora. 400 vs 700: the 700 side is untestable (174 Wells signs never in training, 285 seen 1-2 times; Wells splits of M77 signs: -0.0007 nats/sign, CI -0.0096..+0.0067). Testable signs lean slightly below 417 (greedy peak 387, CI 387-407; size picker right 1/4 calibrations, so a direction not a count); shape-only list (353) beats M77 by +0.018 nats/sign (CI +0.006..+0.032) -> red team #40. 8/9 headline tests unchanged; #3 p 0.09 after ticked fish merge (same effect, 61% vs 7% final; lost power). Wrong merges: stroke numerals of different value, chained hapaxes. Settling 700 needs drawings/photos of the ~460 rare Wells signs. 5 ledger rows (1,131). News sign2vec-2022 -> done.
- 2026-11-18 R38 red team of consensus_corpus DONE (prereg; experiments/redteam_consensus; board #38 mixed). A (13% disagreement) SURVIVES: corrected fish pairing is best of all 120 pairings (12.6% vs next 14.2%, old pairing 28th); doubled-sign rule symmetric; on objects the fixes were not fitted to 14.0% (12.2-16.0); alignment settings 10.5-13.2%; Harappa 17.5% vs Mohenjo-daro 10.8%. B WEAKENED: #3 survives (p=0.043, 30/30 noise runs); #7 cannot be confirmed by both editions (4-8 lines) and the consensus subset flatters it (20/20 vs 17/24 dropped); #10b passes 3/5 at 1x and 2/5 at 1.5x with rare-sign-targeted noise (failures just under 0.75). APPLIED: README Known weaknesses 19% -> about 13%; caveats on #7 and #10; ASSUMPTIONS A3; site finding cards #7/#10; dixit news 1-in-5 -> 1-in-8. merge_rows.py gained --skip for running experiments (partial rows of R40/N5 had been picked up and were backed out). 107 ledger rows (1,238).
- 2026-11-18 R40 red team of the shape-only sign list DONE (prereg; experiments/redteam_signlist_shape; board #40 mixed). WEAKENED: scoring is fair (label-count invariant, reproduces +0.0179 nats/sign); survives numeral separation and no-hapax chains (+0.016, CI +0.003..+0.029); beats 300 random structure/frequency-matched merges (p=0.003); frequent-sign-only merges +0.011. But: half the gain is one merge (plain fish M67=M70=M72, +0.008), which likelihood cannot tell from three signs sharing slots; an UNK class for signs seen <=2 times recovers +0.011; FAILS pre-registered replication on post-1977 ICIT texts (+0.008, CI -0.009..+0.026); frequent-token gain CI touches 0. 387 peak not retested. Site must NOT say "texts lean below 400"; News sign2vec-2022 reworded: texts do not settle the count.
- 2026-11-18 N5 round_seal_format DONE (prereg; board #39 mixed). #34 lead FAILS: round seals rarely open with a numeral (3/28 vs 13% of length/site-matched squares, p=0.72) and are not clearly shorter (4.5 vs 4.9, p=0.27); #34's "numeral-opening" type was only 24% numeral-first. Round seals do lack closers (14% vs 45%, Holm p=0.003; same texts as #34, not independent; home = abroad). Held-out round seals outside #34: 2 (power 0.01; ~100 needed). Format matching explains only 24% (CI 18-30%) of the off-order excess (+1.58 of +2.07 bits/sign remains, p=1e-4; planted checks 100% power, 3.8% false alarms). Find-spot adds nothing (square seals abroad +0.23, p=0.32; round abroad vs home +0.17, p=0.49). Off-order goes with round shape; foreign-names-by-findspot unsupported; a distinct practice/genre on round seals stays open. README #4 unchanged (already says shape, not findspot). Red team #41 launched. 9 ledger rows (1,252).
- 2026-11-18 R41 red team of round_seal_format DONE (prereg; board #41). (a) closer deficit SURVIVES: 14% vs 51% (closer list fixed; p=2e-4; 11/11 variants, weakest W740-only p=0.023; LOO worst 5e-4). (b) WEAKENED by a bug in #39 (split "W817;W861" on spaces, so openers W817/W861 and closers W154/W156/W526/W527 never counted): format matching removes 36% (CI 31-41%), 42% under Wells grammar, 54% under position-only (remainder n.s. there); post-hoc broader format 42-71%. Excess +1.2-1.35 bits/sign remains (p=1e-4). Shape labels are true round codes (7 cylinders; 5/8 home rest on ICIT type code; excluding changes nothing). Disputed Gulf readings drive nothing. Find-spot test power 0.27 vs +0.5 bits. README #4 correction paragraph extended (closer deficit; format explains a third to a half; find-spot limit). 3 ledger rows (1,255).
- 2026-11-18 N7 genre_floor DONE (prereg; board #43 negative). Detection floor at ~2,270 texts with power 0.8: 0.57 bits/text (formula model, genre differing in vocabulary + formula + length); HMM never reaches 0.8 up to ~0.5 bits on Indus-planted genres; 0/10 null false alarms. Length-only genres detectable at ~0.17 bits. Real Indus object type 0.15 -> genres-from-scratch CLOSED at stated power (NEGATIVE_ATLAS 4.10, site "Can't test yet"). Near-copy families rebuilt by leader clustering (largest 571 -> 8). 3 ledger rows (1,258).
- 2026-11-18 N6 m99_relator DONE (prereg; board #42 untestable). Known-answer gate failed before any Indus run: thinned Ur III/OB legends (1,285 texts) recover "son of" 3/100 and 0/100 vs bar 80/100; title false flags 0-0.6%. Only 2-5% of "son of" texts split into two attested parts at Indus size (18.5% at full Ur III size, where the test ranks dumu 1st of 52). NEGATIVE_ATLAS 4.11. Reopen: ~4x more texts (CISI vol 3) or synthetic 400-sign corpus prereg. 3 ledger rows (1,261).
- 2026-11-18 N8 forward_predictions DONE (board #44). Seven predictions hash-frozen (docs/prereg/forward_predictions.md + fp.py, 10:39Z; PREDICTION_REGISTRY A5): F1 round seals end in a closer <=25%; F2 round order >=0.5 bits/sign worse under square-seal trigram; F3 M342 rarer on pottery given length; F3b M342 not concentrated on storage jars; F4-A1 no 5-stroke before M328 (amendment A1 after dry run, before forward scoring); F4b M328 OR>=3 on offering-scene tablets; F5 M67/M70/M72 behave as one sign. Kalibangan dry run: only F3 scorable and FAILS (12 vs 10.7 expected; -0.056 bits/text vs baseline); exploratory Harappa/Mohenjo-daro agree -> F3 retired (self_label's "M342 rarer on pottery" was a length effect). Scoring triggers: CISI vol 3, HARP spreadsheet (~2027-01-05), >=20 new scorable texts, >=8 new round seals: run fp.py --mode forward then fp_a1.py.
- 2026-11-18 N9 m342_offsite DONE (prereg + A1; board #45 untestable). 65 consensus pottery texts at Harappa/Lothal/Kalibangan (Lothal none): power 0.47 for 1.5x (gate 0.8; ~250 needed); plant finds 2x 98%, nulls ~5%, control M99 flat. Descriptive: consensus 1.43x (p=0.057); ICIT same sites 0.80x (265 texts, power 0.92, wrong direction). NEGATIVE_ATLAS 7.8; leans against M342 marking vessels; reopen with HARP sherd DB. Fable plan 7 list now COMPLETE. 5 ledger rows (1,272).
- 2026-11-18 tngraffiti.in checked in the owner's browser (Caddie extension; bot check passed). It shows only per-sign summaries: counts by site, pottery type, depth and site type (Filter), sign-pair/triplet counts (Concordance), and a hand-picked "Compare" page of graffiti/Indus/Tamili look-alikes. No per-sherd records, no sherd IDs, no link from a mark to a Tamil-Brahmi text -> does NOT unblock tn_brahmi_graffiti (still n=0 identified marks). Nothing here bears on reading Indus signs.
- 2026-11-18 Outreach inbox check: 1 reply, 2 bounces, rest pending (details private in docs/outreach/REPLIES.md). Expert view received that the Susa "text O" signs (Louvre Sb 9382) are not Indus-like and that no Linear Elamite object with Indus signs is known -> Sb 9382 digraphic lead downgraded; paid Louvre image request dropped.
- 2026-11-18 Text O (Sb 9382) closed. Read Desset 2026 (LE monograph, pp. 44-47, Table 2.1) + Hatamti doc 15 + Louvre photo: a Linear Elamite sign list (no repeats); proposed Indus matches (Fuls 2024) carry LE end-of-stroke dots that Indus lacks; none of 45 known LE inscriptions has Indus signs. Museum confirms no edge photos exist. Paid image request dropped; site data-ask and NEGATIVE_ATLAS 9.3 updated. experiments/desset_textO/NOTES.md.
- 2026-11-19 ~01:00 Overnight consult (Opus advisor; Fable plan 8 from earlier tonight reused, restored from fable52_plan8.raw.txt after a failed rerun blanked it). Both: odds of a breakthrough on in-hand data <1-2%; respected paper 50-70%. Launched three Opus agents alongside the mismatch study: (B) sealed HARP prediction pack (docs/prereg/harp_pack.md); (C) red team of bench_restoration; (D) audit-and-benchmark paper draft docs/paper/AUDIT_DRAFT.md.
- 2026-11-19 redteam_bench_restoration DONE (prereg redteam_bench_restoration; experiments/redteam_bench_restoration/RESULTS.md). SURVIVES, 0/4 kill criteria. Independent reimplementation: rebuild gaps +0.35/-0.498/-0.07 pts (transformer marginal); leakage 107/296 = 36.1% (rule-dependent: 7% exact-only to 50% two edits; their split is the documented object hash, 1,585/1,585, and 36% is the median of 200 random object splits, 31-41%); clean Hit@1 transformer 28.5 vs my KN trigram 30.3 (-1.8, CI -4.5 to +0.8; tf <= trigram under all 10 leak rules; vs Witten-Bell +0.5, so 'ties' not 'loses'); blend leaked 57.8 vs clean 30.5. Publication wording: quote 36% with its rule ('<=1 edit or contained'), not as 'copies'. No README/site number changes.
- 2026-11-19 harp_pack SEALED (docs/prereg/harp_pack.md + loader/score/power hashed 06:39Z, before the HARP sheet). Kept, power >=0.92 at likely size (alpha 0.05/13): C1 M342 rarer pre-firing, C2 M391/M343/M267 commoner pre-firing, C6 M342 new pottery vs seals, C7 tier x lot, C9 numeral vs rim. Dropped: C3 0.34, C4 0.28, C5/F3b 0.39 (stays under forward_predictions), bangle/implement/rod/ticked-fish/new-oval 0.00. Pessimistic size: only C6, C9 stay powered; min-n gates frozen in power.json. Run score.py once when the sheet arrives (~2027-01-05).
- 2026-11-19 bench_restoration_retrain DONE (board #53, prereg bench_restoration_retrain). Their unchanged code on our readings: purge (177 near-copy train texts dropped) vs size control (177 unrelated dropped), same 303 test texts: KN-3 35.4 vs 41.7, transformer 33.1 vs 39.0, blend 36.2 vs 43.4 Hit@1 -> leakage inflates by 6-7 pts (P1 confirmed; >=5.7 in 100 random controls, post hoc). Transformer - KN-3: -2.3 purge, +0.2 family (P2 confirmed). Corrections: deposit DOES drop exact repeats (their readings); our "20 exact copies" are reading differences (their models 34% on them, our trigram 80%); "about 10 points" mixed leakage with difficulty.
- 2026-11-20 guess_rehearsal DONE (prereg; board #54 negative). Owner asked whether history-informed guesses of sign meanings could work; rehearsed blind on 40 proto-cuneiform signs (8 classes). Best condition picture+context 27% on non-recognised signs (bar 40%); all guessers identified the script; 2/7 memory-recognised signs wrong. By the frozen rule no Indus meaning key is made. Exploratory: context alone gets goods vs people/places 78% (base 70%, p=0.0003), the level README #9 already reaches.
- 2026-11-20 fish_tick_closer DONE (plan 9 story 3; prereg fish_tick_closer, hashed 21:29Z; experiments/fish_tick_closer/RESULTS.md). UNDERPOWERED by frozen rule: known-answer gate 0% detection on dev (needs 80%; only 2-4 planted tokens/base after near-copy collapse). P1 dev 0/5 bases, pooled p=0.70 (estimates lean against); held p=0.99, new sites p=0.35. P2 dev 20/21 p=0.026 (needs 0.01), held p=0.61, new p=0.50; dev hint gone once post-closer texts leave the null (p=0.39). README #3 unchanged.
- 2026-11-20 parpola_rules34 DONE (meaning_claims rules 3-4; prereg parpola_rules34 hashed 22:11Z; experiments/parpola_rules34/RESULTS.md). R3 M87 as fish stand-in: UNDERPOWERED (gate 2%; dev p=0.22, held 0.31, new 0.23). R4 M403->M87: fixed pair supported, L1 (dev 23/48 p=0.0014, held 4/17 p=0.003, new 4/9 p=0.0009; gate 96%); squirrel partner 0/74; red team fragile only on the prereg near-copy collapse, which chains 571 dev texts into one family (flag for fish_tick_closer). Not a reading: M87 is also tall-stroke 2.
- 2026-11-20 weight_sign DONE (meaning_claims rule 2; prereg weight_sign hashed 22:19Z; experiments/weight_sign/RESULTS.md). UNDERPOWERED. Parpola 193 is M206/M208 (hatched pan under a bar), not M197; only 9 texts, untestable. M197 fresh data (Hemmy DK-G weight houses + Chanhu-daro): 5 texts, gate 0.07. Seen assemblage data, size-matched null: 13 vs 8.5, p 0.0014, but gate 0.25 and jar M342 also passes (p 0.003), so exploratory only.
- 2026-11-20 fish_tick_closer_v2 DONE (prereg fish_tick_closer_v2 hashed 22:23Z; experiments/fish_tick_closer_v2/RESULTS.md). Non-chaining greedy de-dup keeps 1,507 of 1,698 dev texts (v1 collapse 971; largest family 571 -> cluster 7). Gate still fails on dev (P1 0.00, P2 0.25; bar 0.80), so the stop rule applied: UNDERPOWERED, no real test run. The collapse was not the main cause; plain fish + closer is too rare, and the 4-of-5-base P1 rule is unreachable (2 bases get 2 planted tokens). 20 effective tests counted with v1.
- 2026-11-21 count_index_rehearsal DONE (plan 10 Route 1 step 1; prereg count_index_rehearsal hashed 01:38:55Z; experiments/count_index_rehearsal/RESULTS.md). NO-GO by frozen bars: proto-cuneiform power 0.28 (bar 0.80), AUC 0.61, head bal.acc 0.50, because PC person/office/place heads take many numbers (no frozen class there). Latin passes (power 0.995, AUC 0.988), planted Indus gate passes (power 0.986). PE descriptive only (no labels; 95% called counted). No index computed for real Indus heads; step 2 not run.
- 2026-11-21 outreach round 7 SENT (AgentMail, owner's standing approval for new recipients with one specific ask): Miller (Harappa craft-area list for the blind bead-workshop test), Shinde (Rakhigarhi 2013-16 inscribed objects as held-out texts). Log: docs/outreach/round7/send_log.json.
- 2026-11-21 uniformity_benchmark DONE (plan 11 candidate 1; prereg uniformity_benchmark hashed 07:57:43Z; experiments/uniformity_benchmark/RESULTS.md). Frozen site_signal classifier at Indus size (621 texts, 200 draws): Ur III Umma-Girsu 0.885 (frame removed 0.884), Puzriš-Dagan-Nippur 0.807 (0.838), Latin Britannia-Germania 0.713 (0.657), Uruk IV-III 0.834 (0.877). Indus 0.49 is below every reference. K1 not triggered (3/3 name-bearing pairs >= 0.65), so the README "no large city-specific sign stock" line is now calibrated; K2 triggered narrowly (Latin 0.657), P3 refuted.
- 2026-11-21 round_reverse DONE (plan 11 candidate 6; prereg round_reverse hashed 07:59:45Z; experiments/round_reverse/RESULTS.md). NO DENT: reversing the 31 round-seal texts leaves the KN format-matched order excess at +1.35 vs +1.30 forward (ratio 1.04, CI 0.80-1.29); planted direction-error control recovers 100/100. Round texts score like shuffles in both directions; finding #4 is not a reading-direction error.
- 2026-11-21 ensemble_rehearsal DONE (plan 10 Route 3; prereg ensemble_rehearsal + Deviation 1; experiments/ensemble_rehearsal/RESULTS.md). KILL by frozen bars: 10 blind guessers on 40 proto-cuneiform signs, 14 recognised by some guesser, 26 scored; >=70% agreement covers 4/26 (15%) at precision 1/4 = 25% (CI 1-81%). Precision flat 25-36% from 0.3 to 0.7 agreement; plurality vote 27% = majority class; single-guesser mean 24% (8-38%). Agreement beats the permutation null (p<=0.009) only because the models share errors (4 called NAGAR the fish sign). Agreement does not mark trustworthy picture guesses.
- 2026-11-21 redteam_uniformity DONE (prereg redteam_uniformity hashed 08:27:24Z; experiments/redteam_uniformity/RESULTS.md). STANDS WEAKENED. Like-for-like Indus MD-Harappa through the benchmark's own code is 0.549 (p~0.07-0.10), not 0.49; 0.52-0.55 under 5 sign lists. Vocabulary cut to 400 classes does not lower references. Leaks matter: Ur III owner de-dup + no {d}/{ki} + signs + top-400 + frame drops Umma-Girsu 0.873->0.709 and Puzrish-Dagan-Nippur 0.763->0.584 (93/side); Latin without military stamps 0.685. Chanhu-daro vs Harappa 0.67 at 40/side (lead). Power: 15% local stock found 100%, 10% 40-83%. README must not say 'unusually uniform', 0.49 or 0.71-0.89; safe wording in RESULTS.md. 8 ledger rows.
- 2026-11-21 uniformity_paper step1 DONE (prereg uniformity_paper_step1 hashed 15:29:22Z; experiments/uniformity_paper/step1/RESULTS.md). A SUPPORTS: Linear B Knossos vs Pylos (DAMOS) 0.904 at 227/side, 0.780 series-balanced, 0.793 strict name-free (gates pass) vs Indus 0.553. B names objection ANSWERED 2 of 3: Latin name-free 0.719, Linear B name-free 0.793; Ur III Umma-Girsu name-free + owner de-dup 0.618 is UNDERPOWERED (76/side, gate 43%); Latin name-free + frame removed falls to 0.564 (Indus level). Planted local names: 80% detection only when 50% of seals carry one; 0.55 compatible with names on up to 20-30% of seals. C 0.55 IS A SAME-CITY NUMBER: MD DK vs HR+VS 0.547 vs MD-Harappa 0.514 at the same size (M77); DK deep vs shallow 0.457; Harappa F vs AB 0.544 underpowered. Proto-Elamite not run (22 non-Susa tablets). Deviation: C8 failed (Harappa 200 < 204), rerun exploratory at 200 (0.553).
- 2026-11-21 redteam_uniformity_step1 DONE (prereg redteam_uniformity_step1 hashed 15:43:36Z; experiments/redteam_uniformity_step1/RESULTS.md). BROKEN on the reference side (K1): Linear B Knossos vs Pylos series-balanced with scribal hands held out of CV = 0.524 (gate 97%; tablet CV 0.774); two scribe groups inside one palace separate as well as the palaces (Knossos 0.883 vs 0.876, Pylos 0.861 vs 0.886), so Linear B is an office/scribe signal, not a site reference. Indus side stands: MD-Harappa minus MD DK vs HR+VS = -0.020 (confirmed findspots -0.007, near copies dropped -0.006, 5 sign lists -0.03..+0.07), MD random halves 0.539; Harappa-only 15% stock caught 93%. Latin survives: name-free between 0.713 vs within-province 0.629 (+0.084). Formula-word removal drops only Latin to Indus level (LB 0.832, Ur III 0.689, gates under 80%). Paper must drop Linear B as a site reference; safe wording in RESULTS.md.
- 2026-11-21 uniformity_paper step2 DONE (prereg uniformity_paper_step2 hashed 16:12:08Z; experiments/uniformity_paper/step2/RESULTS.md). PART 1 whole legends SUPPORTED: Ur III Umma-Girsu 0.86-0.88 vs within-city reign/collection floors 0.55-0.72 (min delta +0.158, CDLI one-per-seal replicates), Latin instrumentum +0.123/+0.143, OB underpowered; name-free REFUTED: Ur III Umma-Girsu 0.599 = Umma reigns 0.590 (delta +0.009, gate 82%), Latin/OB name-free underpowered. PART 2 kill rule fired: MD-Harappa seals 'same' in 3 pools (delta +0.005/+0.014/+0.042, power 98-100%) but Chanhu-daro is the most distinct site (0.61-0.68 vs both cities, 2 editors; Harappa-Chanhu 'differs' q_floor 0.07-0.10, yet q_chance 0.25-0.29); MD-Harappa sealings differ (+0.10/+0.12); tablets +0.32 is a copper-vs-moulded subtype confound. Drop 'no structure at any scale'.
- 2026-11-21 redteam_uniformity_step2 DONE (prereg redteam_uniformity_step2 hashed 17:03:52Z; experiments/redteam_uniformity_step2/RESULTS.md). (a) BROKEN on the name-free half by rule A1-iii: strict name stripping moves Ur III Umma-vs-Girsu name-free to +0.052 over the Umma reign floor (gate 80%); name-bearing half stands and sharpens: with toponyms/gods/theophoric names removed min delta +0.102 (CDLI +0.093), with personal names removed +0.027 (not above), so place lives in personal names; reign floors carry a dated royal formula (nita vs lugal kal-ga). Audit: Ur III tagging sound (0-4%), Latin weak (42% leak). (b) MD-Harappa STANDS WEAKENED (delta vs null +0.014..+0.054, nothing differs). (c) Chanhu-daro STANDS (delta_cons +0.117/+0.183; q_chance>=0.235); all small-site 'differs' flip under the null. (d) sealings STAND WEAKENED (strict de-dup +0.091/+0.167; cross-object underpowered); tablet-copper-artefact BROKEN (moulded vs moulded +0.150). Indus could carry site names on at most 10-30% of seals (Ur III 99.8%). Do not write 'Indus behaves like name-free legends'.
- 2026-11-21 chanhudaro_followup DONE (prereg chanhudaro_followup hashed 17:43:05Z, code re-hashed 17:51:49Z deviation1; experiments/chanhudaro_followup/RESULTS.md). NO ROBUST DIFFERENCE by rule: Chanhu-daro vs Harappa/Mohenjo-daro seals delta_cons +0.13 to +0.17 in all 4 pairs (M77, ICIT; power 96-98%) but q_chance 0.06 each. Of the gap that is there: not Jhukar period (1 seal), not near copies (de-dup enlarges it to +0.16-0.21), not one findspot (Sq. 9/D), not unicorn format (+0.10/+0.14); about half is a few signs led by M93 (20% of CD seals, 16% final, 0 at HA/MD in M77): dropping drivers leaves +0.078/+0.057. Within-CD depth floor underpowered (n=17).
- 2026-11-21 recchia_rerun DONE (prereg recchia_rerun hashed 18:01:17Z; experiments/recchia_rerun/RESULTS.md). Recchia & Louwerse 2016 LSA geography result NOT reproduced, verdict UNDERPOWERED by rule (full text paywalled; abstract only): M77 seals rank 45/120 assignments (p_exact 0.375), below site-label null (p_label 0.61), all variants p_exact >= 0.21; sealings differ beyond null (p_label 0.025) but not geographically (p_exact 0.54); planted gradient gate 30% seals / 0% sealings at q=0.15 (bar 80%; seals 80% at q=0.20). No conflict with MD=HA seal uniformity (LSA cosine 0.0621 vs within-MD q95 0.0624, knife-edge; de-dup 0.0620 vs 0.0671).
- 2026-11-21 uniformity_paper revision DONE (prereg uniformity_paper_revision hashed 19:24:19Z; code unchanged; experiments/uniformity_paper/revision/RESULTS.md). MD-Harappa tie holds (bootstrap CIs include 0, median delta +0.010 to +0.034) but TOST at 0.05 fails (supportable margin ~0.11); Ur III stays above margin (lowest 2.5% +0.107) and survives removing owner / father / patron names one at a time against every ORACC and CDLI floor (min +0.114, gates 100%), all-names removal fails (+0.047); JSD agrees with NB (MD-HA tie, Ur III separates), LR agrees except icit_sealtype at delta 0.0504; Latin weakened (bootstrap CI includes 0, JSD within > between, no object class carries place); M93 recoding does not remove the Chanhu-daro gap (dropping it removes ~45%); unicorn-only MD-HA delta +0.05, p_floor 0.14, power 96-98%; name bound: Ur III-like names excluded only at 40-50% of legends. Deviation: report run via direct import (rev.py report picks up uniformity_benchmark/report.py).
- 2026-11-21 paper 2 review-2 fixes. R1-R7 wording fixed in main.tex (no-names Ur III gap +0.030 stays above the Girsu reign floor, short of the 0.05 margin; 0.11 = one-sided 95% upper limit for this pipeline; 'all six structural floors'; small sites 37-67 per side with MD-Dholavira not beyond floor; Fig 2B exceed_obs 45-55% vs detect 17-40%; name bound conditional on three spelling models). R10 contrast (prereg uniformity_paper_contrast, hashed 22:40:46Z, no new runs): Ur III (Umma reigns) minus Indus gap +0.13 to +0.16, all 95% CIs above 0 (lowest 2.5% +0.034), margin met in 2 of 3 pools; unicorn not established. R9: 1,263 of 1,792 ICIT MD+HA seal records (70%) link to an M77 seal; suspect links 6203 and 6204/6124 noted. R12: REVIEW_2's 'hashes committed before first run' is wrong (boot/names/diffuse finished before commit f8c33a1); paper states the accurate timing. Referee extras U1-U5 queued above, not run. Stale sentences in step2, redteam step2 and revision RESULTS marked with dated corrections.
- 2026-11-22 paper 2 referee checks U3+U4 (prereg docs/prereg/uniformity_referee_checks.md, commit 400f20b 22:55:08Z, first draw 22:55:39Z). (a) Harappa floor: mound split underpowered at n 59; Harappa halves not beyond floor, upper limit 0.14 (weakening; partly size). (b) joint MD resampling: every interval includes 0; upper limit 0.08-0.10 (about 0.1; pre-registered 'about 0.11 holds'); joint Ur III minus Indus contrast meets margin in all 3 pools. Red team: seed, F vs AB split, near-copy drop (no-op: clean() already removes cross-side near copies) change no verdict. Secondary joint mode of (a) unusable (floor shrinks below n; logged, not interpreted). Paper main.tex updated (abstract, methods, results, floors table, limitations, App. A). README / finding 12 unchanged (no claim changed); site not redeployed.
- 2026-11-24 meaning_calibration prereg: two Fable reviews before sealing.
  - **Review 1 (FIX).** Use document units and stop collapsing numerals. Class-match the decoys, show the decoy writer opaque IDs, add a chance baseline, and draw candidate pools by script. Keep the forms faithful to the Indus code paths, with dev then held-out, and report intervals.
  - **Review 2 (FIX).**
    - Sizes are 1,680 dev + 565 held-out.
    - E (object class) has too few Linear B sealings and vases to calibrate. It becomes a power report, and MC-MUK19 is listed as uncalibrated.
    - Drop the face labels. Poisson power needs a 99th percentile ≥ 1.
    - F eligibility is ≥ 10 dev and ≥ 3 held-out next-tokens. Plant ceil(0.4n). Use 30 true claims. Use the p34 summed-secondary null.
  - **Decision:** all fixes applied. The study now calibrates form F, which sits behind the two S meaning rows (murukan partners, six + fish). Sealed 2026-11-24T09:02:39Z: prereg, load.py, fcore.py, kill.py.
- 2026-11-24 meaning_calibration v1 kill test FAILED.
  - Planted power was 0.455, against a bar of 0.8. False alarm was 0 of 1,000.
  - All 85 failures came from the p-floor of one-partner nulls (fewer than 99 pseudo-partners). All 71 planted heads with 99 or more survived.
  - E (object-class) power is enough on only 5-6 of 467 tokens.
  - Sealed stop. Atlas 3.5 added. No scorecard change: the murukan row uses a pairs null, and rule4 is not used one-partner anywhere else (checked by grep).
- **Fable advice:** run a sealed v2 with three changes:
  - a resolution gate (99 or more dev pseudo-sets, else "U-resolution");
  - plants of a main partner plus 1-2 secondaries, as the real rows use;
  - a coverage bar of at least 50% of eligible heads, with fresh seeds 20261125+k.
  - The v1 failure stays in the ledger, and the v2 kill test is disclosed as confirmatory. If v2 fails, stop for good. Study 2 (R-row symmetry audit) comes next either way.
- **Decision:** follow this advice.
- 2026-11-24 meaning_calibration v2 DONE.
  - **Kill test:** passed. Power was 0.987 and false alarm 0.
  - **Claims:** Writer A wrote 30 true claims and Writer B 30 uninformed ones on opaque IDs.
    - A: S 3, U 27 (mostly U-resolution), R 0.
    - B: S 0, U 22, R 8.
    - Chance: S 0 of 1,500.
  - **Sealed measures:** false-refutation 0 of 30 (bound 7.4%) is met. AUC 0.67 misses its bar, and the test is underpowered (U share 0.9).
  - **Reading:** the test rarely errs but mostly abstains. True claims name very frequent partners, whose nulls are too small.
- **Fable advice:** a sealed scorecard addendum 4 with 2 blind raters, plus caveats; the 3 true passes are one formula cluster, and the uninformed claims never saw the corpus.
  - Fable advised no Latest-updates entry. I overrode that after the raters moved murukan S → U: a tier changed, so it counts as a real result.
  - Next is study 2 (R-row symmetry audit), then the 95% ladder point and Scott key bench, then study 3.
- **Done:**
  - Addendum 4 sealed. Raters L and M both gave U, so MC-PAR-murukan-partners moves S → U.
  - `staleness.py` now knows the addendum 2-4 raters.
  - Site rebuilt with a page note and an update entry. Not deployed.
  - Scorecard counts: S 10, U 26, R 8, N 17, P 4.
- 2026-11-24 study 2 r_symmetry DONE. The prereg had a fresh Fable review (10 fixes) before sealing. Code addendum 1 was sealed, and power.json was committed before any variant statistic.
  - **HOLDS:** licence-pairing, tablets-tokens, emblem-organisation, other-language.
  - **UNCHECKED:**
    - stroked jar: every list is invariant or merges the signs, and M77 power is 0.65;
    - cup-vessel-fee: 1 family. Its other-edition Q3 stand-in meets the survive bar, but this is the period drift already known from m328, so the ARTEFACT rule is also triggered and noted.
  - **Scorecard addendum 5.** Raters O and P agreed on R for 5 rows. On LAU10-other-language they split R/U, and Q gave U, so that row moves R → U.
  - **Counts:** S 10, U 27, R 7, N 17, P 4.
  - Site rebuilt with an update entry, since a tier changed. Not deployed.
  - **Next:** a 95%-coverage ladder point plus the Scott key bench, then study 3 (anchor-recovery ceiling for L2 in Linear B).
- 2026-11-24 lb_shape_ladder addendum 1 (sealed): refute holds at 95% coverage (20 of 20, control 1) and at 90% (17 of 20, control 0). The coverage standard drops to 90%, so the Scott (Dunn) key (~95%) is benchable refute-only.
- The coordinator asked for at most 3 subagents at once, for rate limits.
- 2026-11-24 study 3, anchor_ceiling (main line b). Fable drafted the design. A fresh Fable review returned FIX with 9 edits, and all 9 were applied:
  - truth frozen before the kill test, with plants at the real field sizes;
  - an explicit plant rule;
  - a supervised control, with the claim capped at the smallest powered strength;
  - k = scored fields + 1, and adjusted Rand on kept words only;
  - a ≥ 3 held-out words gate and a stop rule;
  - "≥ 4 of 5 draws" named a stability check;
  - per-rung shuffle nulls;
  - measure signs excluded from ideograms, and half brackets stripped;
  - high licenses the Indus run only.
  - Prereg sealed 12:05Z. The word list was sealed with it (92 union words; `draw_docs` checked against `fcore.draw`).
  - Two blind labellers (fresh agents, no tools, lexicon and etymology only): κ 0.881, 69 words kept. Labels hashed before any word × anchor count.
  - Scored fields: place 25, admin 14, land 8, occupation 8, goods 5, person 5. Textile (2) and religious (2) go to "other".
  - Per draw, 4-5 fields have ≥ 3 held-out words, so the stop rule (< 4) is not triggered.
  - Code (`core.py`, `kill.py`) sealed after one planted smoke run (strength 1.0, one plant, draw 0: adjusted Rand 0.03). That run already suggests the sealed plant rule dilutes the tie: a document with several eligible words carries only one word's value. No change was made.
  - Limit: both labellers are the same model family, so κ may reflect shared priors rather than independent expertise.
  - **v1 kill FAILED.** Power at strength 1.0 was 0.0, with median adjusted Rand -0.0004. The cause is the method (average-link chaining, add-0.5 smoothing, and an unreachable bar for 5-word fields), not the plant.
  - The v1 null corpus was stopped unread, because one-anchor shuffles against the real truth would have exposed the real A2 association (flagged in Fable's v2 review).
  - **Fable decided on a v2, the last version.** It changes the smoothing (base-rate shrinkage) and uses per-variable blocks. The method (k-means or Ward) is chosen on separate seeds. Only scoreable fields are planted (pool-matched). A supervised gate (dev and held-out) runs first, and the null permutes the whole anchor tuple.
  - The fresh Fable review returned FIX with 10 edits, all applied. v2 sealed.
  - If v2 fails, main line (b) falls back to L1, and the next study is the supervised-only ceiling. Nothing goes to the scorecard. A NEGATIVE_ATLAS entry comes after v2.
  - **v2 result: the supervised gate FAILED**, so the study stops as sealed ("profiles too thin at this size").
    - Selection chose k-means (held-out adjusted Rand 0.199, against 0.137 for Ward).
    - Dev leave-one-word-out recovery was ≥ 0.95 for every field.
    - Held-out true-field centroids gave a median adjusted Rand of 0.56 (bar 0.8), with person at 0.65.
  - NEGATIVE_ATLAS §3.6 added.
  - Main line (b) falls back to L1, as sealed. The real anchor × word association was never looked at.
- 2026-11-24 **Fable's ranking after study 3.** Odds of the 10-value bar by 2027 stay under 1%.
  1. **Scott (Dunn) key bench**, first.
     - IC refute against shape-keeping shuffles: a Sanskrit lexicon at LMIN 4, with slashed alternatives scored as stated.
     - Kill test: planted power ≥ 0.8 at the real corpus's null width (not a planted corpus's, which is how `yj_ic_refute` overstated power), plus a lexicon-saturation check under her sound-swap rules.
  2. **Tablet picture × text on distinct moulds** (L1), class level only.
     - Labels permuted within site; label-swap plants to power ≥ 0.8.
     - Only picture classes the `scene_text` raters agreed on.
  3. **Edition full-text sweep for stamp-sealed tablets** (c). Kill test: recall ≥ 0.8 on known stamped tablets.
  - **Study 3 consequences:**
    - The "supervised-only ceiling" is dropped, replaced by a recovery vs documents-per-word curve (a minimum-count rule for the U-row table).
    - Per-sign held-out profile tests at 2-5 documents are presumed untestable: sign × object, sign × site and the copper emblem out of sample.
  - **Decision:** run them in that order.
- 2026-11-24 **Scott (Dunn) key bench** (`scott_ic_refute`).
  - Fable drafted the prereg. A fresh Fable review returned FIX with 10 edits, all applied. Licensing fixes: `/.local/` is now in `.gitignore`, and the values quoted in `key_hunt/candidates.md` are redacted in the working tree. Whether to rewrite the history of commit fa6d5e6 is the owner's call.
  - 7 hand overrides, sealed before any code ran.
  - **Result:** coverage 94.4%. K2 failed at LMIN 4 (random keys fit 0.70) and passed at LMIN 5 (0.43). W_real was 0.061. **K1: 0 of 5 → untestable at stated power.** Her key was not scored.
  - The plant was not formula-faithful (bigram share 0.195 against 0.295), so the power is an upper bound.
  - Atlas 1.1 gained a line.
  - Scorecard row `KEY-scott` still needs sealed addendum 6 (fresh blind raters); not started.
  - Next: study 2 in Fable's ranking (tablet picture × text on distinct moulds, class level).
- 2026-11-24 **Tablet picture × text on distinct moulds** (`tablet_pic_text`). **STOP: untestable at this object count.**
  - Prior art (from an agent search, before the design):
    - Parpola 2008 on copper tablets: the text often predicts the motif (qualitative; URL opened).
    - Oakes 2019 (doi:10.1080/09296174.2017.1406294, unverified): seal residuals, no held-out test.
    - GitHub ADITYA-WORK-MAITI/indus-text-vs-animal (opened): seals AUC 0.51.
    - Wells 2015 sample (opened).
    - Kenoyer & Meadow 2010 (unverified): the same sequence occurs on tablets from different moulds.
    - No held-out test exists for moulded tablets.
  - Fable drafted the design; a fresh Fable review gave 10 fixes, all applied.
  - Undefined ICIT codes were dropped by the frozen Rule B, leaving 61 rows.
  - ICIT code list: the open help PDF has none, and the ResearchGate page returned 403 (not bypassed).
  - Label gate: figure against the `scene_text` consensus gave κ 0.43, so figure moved to rest. Bovine alone holds 34% of rows, below the 50% band, so the study stops by construction.
  - A second fresh Fable review confirmed the STOP. Its fixes: report realised δ, count NaN draws separately, disclose the feasibility caps. Families come out at 59 (the draft said 57).
  - Sizing run: bovine power 0.03 at realised δ 0.10/0.14, and 0.40 at δ 0.24 (20/40 feasible, not counted). False alarms A 4/400, B 13/400.
  - Atlas 5.7 updated. No scorecard change; main line (b) unchanged; nothing published.
  - Next: study 3 in Fable's ranking, the edition full-text sweep for stamp-sealed tablets (kill test: recall ≥ 0.8). Before it, a fresh Fable ranking per the standing order.
- 2026-11-24 **Fable's ranking after `tablet_pic_text`.**
  - The edition sweep no longer goes first. It needs a positives count first: only one firm stamped tablet is known (YBC 5447), and `sealing_hunt` found no stamp notes in 135,198 CDLI texts.
  - Ranked:
    1. **Sizing census** (absorbs the documents-per-word curve). For each open route, find n and the smallest detectable effect. Kill test: it must reproduce at least 4 of 5 known outcomes (the 3 stops; unicorn in `animal_tie_power`, C6/C9 in `harp_pack`). 85%; half a day. It becomes a count gate before any new prereg.
    2. **Positives count gate for the edition sweep.** Needs at least 10 period-appropriate stamped tablets with open editions. 20%; 2 hours.
    3. **Email Fuls for the ICIT picture-code list.** Reply odds 30%; powered at about 136 rows 35%.
    4. **HARP pack readiness** before the sheet arrives (about 2027-01-05).
  - **Odds for the 2027 bar: about 0.3%,** effectively bilingual-only.
  - **Decision:** run 1 next, then the item 2 count. Item 3 (outreach) goes to the coordinator for approval and is not sent yet. `KEY-scott` stays batched with addendum 6.
- 2026-11-24 coordinator: agreed with Fable's ranking; run the census, then the stamp-tablet count. Do not email Fuls: the owner already wrote from their own Gmail. The ICIT picture-code request was added to the owner's follow-up notes (`docs/outreach/04_fuls_corpus.md`, local; `HUMAN_LEADS.md`).
- 2026-11-24 **Sizing census** (`sizing_census`). The prereg (Fable draft) got a fresh Fable review (FIX, 10 items, all applied) and was sealed before any code. The code was sealed before any case run.
  - **Kill test: only family A2 (rate ratio) is adopted.**
    - A1 (binary tie) missed on unicorn: 0.73 vs 0.20 at δ 0.05, too optimistic.
    - A3 (rank correlation) missed harp C9: 0.57 vs 0.82 at n 120, too pessimistic.
    - B (profile recovery) missed anchor_ceiling: adjusted Rand 0.34 vs 0.56.
    - So the shape-only calculator is not a reliable bound.
  - `adopt.py` was written after the run, encoding only the frozen rules and sealed values (disclosed).
  - **Census:** no route with data in hand passes an adopted gate. The A2 passes (jar sign, firing stage C1 and C2) all need the HARP sheet.
  - **U-row curve:** descriptive only. The bar is never reached at d = 2-8, and d ≥ 12 is unreachable, so no minimum-count rule is adopted.
  - `experiments/sizing_census/RESULTS.md`.
- **Standing rule (from `sizing_census`):**
  - A2-family routes must pass the census gate (predicted power ≥ 0.8 at the sealed effect) before a prereg is drafted.
  - Every other route must state its own count gate in two lines before any design work, and run its own planted kill test. The calculator's numbers are not trusted there.
- 2026-11-24 **Stamp-sealed tablet count** (`experiments/stamp_positives/COUNT.md`; frozen rules in the agent brief):
  - 18 count by the letter, so the gate of ≥ 10 passes.
  - But 17 are Old Assyrian envelopes with Anatolian stamps, found by CDLI "stamp" notes. Only 1 is a Gulf-type stamp (YBC 5447), and its stamp is stated only in the AS 16 print edition; CDLI gives "(not given)".
  - **My reading:** a recall test on the Old Assyrian rows measures only CDLI's tagging, not the Gulf target. The sweep should close into atlas 9.2 unless the coordinator reads the gate as "any stamp". Decision sent to the coordinator; no sweep design started.
  - Side note: `sealing_hunt/RESULTS.md` ("only brick stamps") is true for Babylonia but not for the whole dump; not edited.
- 2026-11-24 coordinator: close the stamp sweep into atlas 9.2 (done); `sealing_hunt` correction line added. Next: a fresh Fable list of studies that pass their own count gate on data in hand, plus a HARP readiness check in parallel.
- 2026-11-24 **HARP readiness** (`experiments/harp_pack/READINESS.md`): **partly ready.**
  - What works: all 7 sealed hashes match, and a synthetic 1,276-row CSV scored end to end with no code change.
  - Blockers if the sheet comes as Excel or in HARP's own sign codes:
    - `openpyxl` is missing, and only the first sheet is read;
    - the sign scheme can't be set from outside, so bare numbers make the sign tests UNTESTABLE;
    - there is no concordance hook;
    - there is no HARP-field-number → CISI table, so C7 has no units and C6 is exploratory only.
  - Four inputs are unhashed (`power.log`, `icit_texts.jsonl`, `bridge_WM.json`, `corpus/load.py`).
  - Fix on arrival via a sealed loader addendum, not by editing sealed files.
- 2026-11-24 **Fable plan 9** (`docs/fable_brief9.md`): 7 studies pass their own count gate on data in hand; none moves the 2027 bar (about 0.3%).
  - Key counts:
    - formula share at Indus size is similar for Linear B (0.21-0.22) and ICIT (0.24), so formula reuse may not explain today's key verdicts;
    - 10 anchored values give only about 2 runs of 4+ signs in M77, so clause (b) of the bar can only be met by a non-fit prediction.
  - Ranked: (1) `lb_formula_dial`, (2) `lb_wrong_lexicon`, (3) `ur3_legend_refute`, (4) `certify_size_curve` (Old Assyrian), (5) `lift_certify`, (6) `restoration_vs_icit` (internal structure: needs the coordinator's OK), (7) `key_saturation_column`.
  - **Decision:** start (1).
- 2026-11-24 **`lb_formula_dial` DONE.** Fable drafted the prereg; it went through two fresh Fable reviews (FIX 10, then FIX 6), was sealed as v4, then the code was sealed. Kill test first.
  - **Kill:** K1 reproduced R1 exactly (20/20, scrambled 0, values to 1e-9). D1 was unreachable and dropped, as frozen. G0 did not apply (0.127 against 0.159).
  - **Reading: "Both needed."**
    - F1 × 1.0 passes, 16/20 (at the bar; scrambled 1).
    - F0 × 1.18 passes, 17/20.
    - F1 × 1.18 fails, 12/20.
    - r = 1.07: the loss is in the signal, not the null width.
    - Stress rungs: F2 × 1.0 10/20; about 1.8 values per sign gives 1-2/20.
  - **Consequence:**
    - Scott's "untestable" is predicted by her key's shape. Yajnadevam's is not explained, since his matcher looseness was not dialled.
    - Atlas 1.1 gained a line. No reruns, no tier change.
  - Next in brief 9: (2) `lb_wrong_lexicon`. Consider adding a matcher-looseness dial for the Yajnadevam case.
- 2026-11-24 **`lb_wrong_lexicon` DONE** (brief 9 study 2, plus the matcher dial asked for by the coordinator).
  - The prereg went through three fresh Fable reviews: v2 got FIX for Arm A and REDESIGN for Arm B; v3 got FIX 7; v4 got SEAL-WITH-EDITS 7, including a K2 try cap of 100,000. It was sealed as v5, then the code was sealed. Kill test first.
  - **Kill passed.**
    - K3 densities matched.
    - K1 reproduced 20/20 to 1e-9, including after the LMIN patch.
    - K2 had 0/260 wrong-key passes.
    - KG, the planted modern Greek answer, scored 17/20.
  - **Arm A: "Partly language-specific."**
    - Lexicon passes: H 20, G 17, Id 14, Hu 10, Fi 6.
    - Report-only Spanish passed 20/20, so a refute pass doesn't identify the language.
  - **Arm B: "LMIN 5 alone removes power."**
    - The F0 control scored 8/20; B2 7 and B3 9, with no separable effect from looseness.
    - At LMIN 4 (report-only), looseness costs 1-2 passes.
  - **Consequence:**
    - The coordinator's question (does matcher looseness explain Yajnadevam's low planted power?) is not answered, because that corpus has 47.4% of consonants in long segments against 18.6% here.
    - RESULTS stays neutral on him. Atlas 1.1 gained a line. There are no reruns and no tier change.
  - Next: Fable ranking, which includes whether to do a follow-up with fixed LMIN on a long-segment text shape.
- 2026-11-24 Coordinator OK'd a factual note on `yj_ic_refute`. Checked against its `full.json`: planted 5/20 generous vs 2/20 strict at the real null width; real null 2.1x / 2.7x wider than planted. The note was added to `lb_wrong_lexicon` RESULTS and atlas 1.1. Next: `ur3_legend_refute`.
- 2026-11-24 **`ur3_legend_refute` DONE** (brief 9, study 3).
  - Process: drafted by Fable; fresh review FIX 9, with admin rows recomputed and excess measured on the sealed function (legends 0.255, about 1.6 × M77 at 0.158); pre-seal check SEAL-WITH-EDITS 6; sealed v3; code sealed.
  - The first kill start stopped at A5 (memory guard). Nothing was computed. It was restarted once memory was free.
  - **Kill passed.**
    - K0 reproduced R1 exactly.
    - K1 counts matched.
    - K2 1/20.
    - K3: the planted true reading on Ur III administrative text at Indus excess scored 20/20, and partial keys rose.
  - **L1 = 0/20, a clear fail.**
    - Signal 0.085 is above admin's 0.059, but the null width 0.111 is 2.8× admin's 0.040.
    - Report-only cells: Old Akkadian lexicon 12, LMIN 4 13, citation forms 13 (not interpretable).
  - **Consequence:**
    - Fit-refute has no stated power on seal legends at 1.6 × Indus excess. It does not decide Indus-level corpora, and the cause is not separated.
    - Brief 9's hoped-for pass (that YJ/Scott failures came from their own rules) did not happen.
    - Atlas 1.1 gained a line. No reruns, no tier change.
  - Next: Fable ranking. Candidates: (4) `certify_size_curve`, (5) `lift_certify`, (7) `key_saturation_column`, and a possible null-width study.
- 2026-11-24 **`null_width` DONE.** The coordinator approved it as a new study. Fable drafted it. A fresh review returned FIX 11 and a pre-seal check SEAL-WITH-EDITS 8; sealed as v3, then the code was sealed. Run detached with a pid file.
  - **Kill passed.** K2: admin at legend concentration gives a scrambled width of 0.062 (bar ≥ 0.052).
  - **Fit: F2 fired, no predictor.** Largest leave-one-out residual 0.199 against a bar of 0.18 (cell Dp, the denser lexicon). K3-K5 and the M77 step were not run, as frozen.
  - **Described:** width rises about in proportion to sign concentration (slope 1.05); held-out size slope −0.32.
  - **Consequence:** concentration is a strong candidate for why read seal corpora lose power, but there is no width check for M77. Atlas 1.1 gained a line.
  - Next: `lift_certify`, as the coordinator directed.
- 2026-11-25 **`lift_certify` STOPPED at K0.**
  - Process: Fable drafted it; a fresh review returned FIX and then run (its simulation put the expected lift below 1 point); the pre-seal check returned SEAL-WITH-EDITS 8; sealed v3, code sealed; run detached.
  - A1, A2, F3 and F4 were fine.
  - **K0 failed.** On planted text made only of lexicon words, λ* = 0 in every draw, and development Hit@1 fell as λ rose.
  - **Diagnosis (no bug found):** the full Homeric lexicon gives chance coverage at 81% of positions, and about 19 candidates tie. Only 8.6% of positions sit inside an intact planted word.
  - **Consequence:** this score cannot certify. The held-out-prediction route is untested with a working score. A new score, such as a word-level likelihood, thinner lexicon or reachable-only primary, needs a new prereg and a coordinator decision.
- 2026-11-25 **`lift_score` sealed (v3, tag `lift_score`).**
  - Process: prior art (Snyder, Barzilay & Knight 2010; Berg-Kirkpatrick & Klein 2011, 2013; Luo et al. 2019, 2021); a label-free pilot on planted text; Fable draft; a fresh review returned FIX and then seal (wrong lexicons gain at full dose in 6 of 9 cells, so bar C was added); pre-seal check, 4 blocking fixes applied.
  - **Coordinator decision (2026-11-25):** G does not replace Hit@1 for the 2027 clause. G with bars A to C is the study's own gate for K0 to K4. Hit@1 is reported on every cell as the 2027-clause measure. A G pass alone does not meet the clause. Route rule unchanged: a fail at K0 or K1 closes certify by held-out restoration for this corpus size, then `certify_size_curve`.
- 2026-11-25 **`lift_score` STOPPED at K1; route closed for this corpus size.**
  - K0 passed (G 0.16-0.28 in 5 of 5, scramble and N1 at 0). K1 failed, 11 of 20 against a bar of 16. The real-text dose D was near zero, so plants were diluted to w 0.125-0.625.
  - K2 and K3 record-only: the controls were clean; the true key on real text had λ* = 0 in 20 of 20.
  - **By the sealed rule, certify by held-out restoration on existing texts is closed at this corpus size.** No further score is drafted. The 2027 held-out-prediction clause now depends on more text, or on another kind of prediction.
  - Next: `certify_size_curve`.
- 2026-11-25 **`certify_size_curve` DRAFT v2 (unsealed).** Prior art: no size curve for a key-plus-lexicon restoration gain was found (Ravi & Knight 2008/2011, Nuhn 2013, Snyder 2010, Luo 2019/2021, Fetaya 2020, Lazar 2021, Ithaca). Count gate: Old Assyrian holds 446,876 keyed sign tokens (letters alone 120,432); nested sizes 1-32 u of about 8,000 tokens. The gate passes only if two CC0 Oracc files (sign list, SAAo glossary) are added. Fresh review: FIX then seal; fixes applied. Waiting on coordinator decisions.
  - Correction logged: `lift_score` draws held about 8,050 sign tokens, not the 13,100 its prereg states; RESULTS and atlas reworded.
- 2026-11-25 **Coordinator decisions on `certify_size_curve`:**
  1. Add the Oracc sign list (CC0).
  2. Use the SAAo glossary (CC0) as the lexicon, with the Old Assyrian ceiling lexicon kept as the bound on lexicon distance. Only a small derived lexicon is committed; the 66 MB zip is not.
  3. All Old Assyrian tablets are the primary pool; letters only is record-only.
  4. K0 low dose is 0.25, with 0.125 as the one fallback stated in advance.
  5. K4 runs only at the first size that shows.
  6. Five shuffled keys per draw, with the controls bar computed on those 5.
  7. The 159 "Old Assyrian ?" rows are excluded from the primary pool and run as one record-only sensitivity check.
- 2026-11-25 **Coordinator rulings on sealed `certify_size_curve`:** the 25% A2 clean-count tolerance stays as sealed and disclosed (an integrity abort, not a result bar). Bar C runs exactly as written: a zero difference counts as a miss. If that triggers a "fails" reading at 4 u, it is reported as written, with a one-line note on why.
- 2026-11-25 **While `certify_size_curve` K0 runs (no new Indus compute):**
  - `key_saturation_column` DRAFT v1. Raw read shares already exist (Scott 0.70/0.43, Yajnadevam 0.24/0.20) but depend on shape (0.150 to 0.373 for fixed Linear B rules). The draft tests a length-standardised S, with a shape-invariance kill test first. Its open question for the coordinator is whether to run at all.
  - **Fable plan 10** (`docs/fable_brief10.md`, gitignored), ranked:
    1. `anchor_crossread`
    2. `key_class_coherence` (internal, needs the coordinator's OK)
    3. a size-curve reading note
    4. `anchor_language_id` (heavy; after study 1)
    5. an unread-sealer shortlist

    Fable puts the 2027 bar near 0.1%: one bilingual seal cannot meet it, and about 20 name pairs would be needed for 10 individually checked values.
  - `anchor_crossread` DRAFT v1. Label-free recount: 1,332 clean true Ur III sealer-legend pairs, but only 256 clean mismatches (brief 10 said 4,850). Power is lower than brief 10 said: P(3+ checked sounds) 0.13 to 0.92 at m 5 to 10. K0 at m = 10 with full alignment freedom: mismatched sets pass ≤ 1 of 20 and true sets ≥ 16 of 20. Needs the coordinator's ruling on clause (b).
- 2026-11-25 **`certify_size_curve` STOPPED at K0 (reading 3).** K0a passed (full dose G 0.32-0.41; low dose 8 of 20, the required miss). K0b at the 0.25 dose missed the gain bar: 3 of 10 at 4 u, 2 of 10 at 16 u (about 128,000 tokens; bar 8). Controls were exactly 0, except bar C at 5 of 10, which missed only through zero differences when λ* = 0 (coordinator ruling: report as written, with a note). K3 record-only: λ* = 0 in 21 of 23 real-text draws.
  - **Consequence:** for this score, restoration-based certification is not rescued by more text, up to 16× the Indus draw size. The held-out-prediction clause of the 2027 bar now rests on non-restoration routes such as `anchor_crossread`.
- 2026-11-25 **`key_saturation_column` v2: the fresh review says DROP, not sealed.** The new K0 (S orders refute power across 33 sealed cells) is capped at about 62% ordered by arithmetic from already-sealed numbers, so its fail is known in advance. Fallback 1 would also stop the run (too few length-6 segments). Recommendation: record the raw figures with a shape caveat. This is the coordinator's call, since they asked for a seal.
- 2026-11-25 **`key_saturation_column` DROPPED pre-seal (coordinator decision).** The second fresh review showed its K0 fail is fixed by arithmetic from already-sealed numbers, and fallback 1 would stop the run anyway. Recorded in `docs/test_ledger.csv` (`ksc_drop`). The raw read shares (Scott 0.70/0.43, Yajnadevam 0.24/0.20) are to be recorded with a shape caveat.
- 2026-11-25 `certify_size_curve` is complete: K0 reading 3 is a frozen stop ("Nothing else runs"), so there is no later stage.
- 2026-11-25 **`anchor_crossread` DONE (readings 5 and 4).** Kp 20/20; Kc 0/20. K0 at 15 pairs: B2 13 of 20 (fail), B1 20 of 20 with 1 of 20 mismatches (pass, through fallback F1). Claimed m: B1 15, A 8. Binding cells: R1 (20% unread) has no claim (10 of 20 at 15); C1 (Indus sign statistics) claims 9. A passing set recovers a median of only 1 to 2.5 values.
  - **Consequence:** the minimum anchoring event is more than 15 pairs with direction known. `anchor_objects.md` section 4 stays. This route cannot reach 10 sound values at any size held. Reading 4a would also apply if checked at every rung (R1 had 2 mismatch passes at m = 12); disclosed.
  - Next on plan 10: study 5, the unread-sealer shortlist. Studies 2 and 3 are parked for the owner; study 4 needed study 1 to pass in a way that gives values, and it did not.
- 2026-11-25 **Coordinator:** plan 10's high-ceiling routes are used up. Keep study 5 cheap and short. Draft plan 11 with a fresh Fable agent. Put the raw read shares into the scorecard, with the shape caveat, when it is next rebuilt (pending; no rebuild is due yet).
- 2026-11-25 **`unread_sealer_shortlist` DONE (reading 3).** Sealed v2 after one fresh review. The review fixed the recount (1,909, not 1,911) and made the parsing rules exact.
  - Decisions were ruled pre-seal to keep it small: Old Assyrian out, arm C out, the Yale pool closed, no reviewer yet.
  - K0a passed: YBC 5447 ranked 6 of 1,909, though the features were written knowing it. K0b failed: P453801 ranked 321 with the Gulf word zeroed, so the Ur III rows were dropped.
  - F1 cut a 273-row tie block, so the list holds one new tablet, P415075 (UET 5 184). It names witnesses, not a sealer. It is in `docs/HUMAN_LEADS.md`.
  - No bearing on the 2027 bar.
- 2026-11-25 **Plan 11 drafted** (Fable, `docs/fable_brief11.md`, gitignored).
  - Verdict: no route has even a 1% chance at the 2027 bar (about 0.1%, at most 0.2%). The honest best output is the bounds and negative results.
  - Ranked studies:
    1. oakk_sealing_list
    2. crossread_value_ladder (heavy)
    3. crossread_coins
    4. lexicon_ceiling (needs a ruling on the frozen stop)
    5. key_class_coherence (parked)
    6. decipher_reference_class
    7. foreign_transcribe3
  - Waiting for the coordinator to choose.
- 2026-11-25 **Coordinator's order for plan 11:** crossread_coins first, decipher_reference_class next, then lexicon_ceiling as a new study with its own prereg (it does not reopen certify_size_curve's stop). Skip oakk_sealing_list and crossread_value_ladder for now. No bounds write-up yet.
- 2026-11-25 **`crossread_coins` STOPPED at its gate (F4).** Sealed v2 after a fresh review. The comparer was hashed before any table B existed. Transcriber A holds only 28 names (BIGR 26, Wikipedia 2), against a gate of 30, and the A–B comparison can only remove names. So transcriber B was not run, and no test statistic was computed. The cross-script caveat stays. It could reopen only with a licensed copy of Gandhari.org's legends or another open catalogue.
- 2026-11-25 **`decipher_reference_class` sealed v2** after a fresh review. The main fix: one test for every row, coded alike whether or not later confirmed. Packets for 47 rows were built from pinned Wikipedia revisions and Mnamon pages; the texts are kept outside the repo and their hashes in `packets.sha256`. `build_packets.py` and `score.py` are hashed; `score.py` has not run. The coders come next.
- 2026-11-25 **`decipher_reference_class` DONE.**
  - Agreement: 5 of 6 features pass. ANCHOR fails at kappa 0.72.
  - Readout 1 is INCONCLUSIVE: coder 2 and the majority table pass at 24 of 26, coder 1 is inconclusive at 22 to 26, and the deciding rows are Old Turkic and Safaitic.
  - Readout 1b is a count only. The strong sentence "every past decipherment rested on names fixed from outside" has 3 counterexamples (Hittite, Meroitic, Northeastern Iberian).
  - Readout 1c: 10 of 14 unread scripts also fit the rule, so it is at most a necessary condition.
  - Readout 2: **no read or unread script has Indus's profile.**
  - For the coordinator: whether to reword the "every past decipherment" sentence wherever the project uses it.
  - Next in the coordinator's order: `lexicon_ceiling`, as a new study with its own prereg.
- 2026-11-25 **`lexicon_ceiling` DONE (reading 1).** A new study, per the coordinator's ruling. Sealed v2 after a fresh review. Code hashed and run once, 19 min on 4 workers, under the lock.
  - The leakage checks all held. K0b passed, and FC switched the control to P2 by the pre-stated rule.
  - K0a: the true Old Assyrian key with the same-archive lexicon gave G ≥ 0.02 in 18 of 20 draws at 1 u. Permuted copies and shuffled keys stayed at 0. Hit@1 lift had a median of 0.75 points.
  - Coverage of held-out words: ceiling list 91%, Neo-Assyrian list 32%.
  - **Consequence:** the restoration closure is about lexicon match, not the score or corpus size. For Indus no matched lexicon can exist, so the route stays closed for that reason. The bounds' "for this score" caveat is now answered for one script.
- 2026-11-25 **Coordinator:**
  - Reword the "every past decipherment" sentence. Done: it is corrected in place under "Fresh plan, 2026-11-20".
  - Run `foreign_transcribe3` next, detached with nohup and perl setsid, with a heartbeat line in the log.
  - Hold `crossread_value_ladder`.
  - For clause (b), give the coordinator the exact sentence and the two readings to rule on.
- 2026-11-25 **From-scratch re-plan** (a fresh Fable agent that read only the results, the atlas, the ledger and the preregs; `docs/fable_brief_fresh12.md`, gitignored).
  - **Verdict:** no route on open data has a ceiling above bounds and negative results. Decipherment by 2027 is under 1%, all of it from a new find.
  - **Reconciled against plan 11:**
    - Its items 1 (photo requests for P516366, P453801 and P415075) and 2 (the HARP pack) are already in `docs/HUMAN_LEADS.md` and the HARP plan.
    - Item 6 (Gulf-type seals) and item 7 (cross-read calibration on a second bilingual set) repeat closed or stopped work: atlas 9.2 and `crossread_coins`.
    - New to the project: item 4, a blind reading of 22 unread Kalibangan objects to score the frozen predictions (15%). Also item 5, a third reading from open high-resolution museum photos (25% to find 100 objects).
  - **Consequence, by the coordinator's rule:** nothing has a higher ceiling than plan 11, so Indus moves to low-cost mode after `foreign_transcribe3`. That means monthly monitoring of the ASI e-publications (ids past 61), Zenodo and OpenAlex, CDLI, CISI 3 and HARP releases, and museum image APIs. No heavy compute.
  - The mode ends on any of: a bilingual or named-sealer object; the HARP sheet; 300 new texts; 40 measured inscribed vessels; a 30 px/mm image set; a long text.
- 2026-11-25 **Owner directive (via the coordinator): Indus does NOT move to low-cost mode.** This cancels the entry above. Keep inventing new method families.
  - **Plan 12 families,** ranked:
    1. `layout_word_division`: do gaps and sign sizes on photos mark word boundaries? Kill test first on two read scripts written without dividers.
    2. A disguised-script method tournament.
    3. A per-sign type classifier, transferred from read mixed scripts.
    4. A joint generative model of sealing content, fitted by simulation-based inference.
  - **Dropped:** key_class_coherence and the size-curve note. **Held:** crossread_value_ladder.
  - **`foreign_transcribe3`** is superseded before sealing by `layout_word_division`. Its prior art found that all 3 objects are already in the 54-row foreign corpus.
  - **Subagents now run on Opus,** per the owner.
- 2026-11-25 **Outreach note fact-check** (`docs/outreach/yajnadevam_open_note_DRAFT.md`, gitignored, the owner's to send). About 30 claims checked and 4 errors fixed:
  - the word length in finding 4 (5+ consonants, not 4);
  - a bug disclosure added: the strict-dictionary figure was bug-affected, and an unsealed fixed rerun gives p ≈ 0.03, still under the bar;
  - the numerals wording;
  - "two opening signs", not three.
  - The generous-column finding holds after the bug fix (p = 0.17). The Substack quotes are unverified.
- 2026-11-25 **Plan 12, family 2 (disguised-script tournament) closed at the gate before sealing.** This is the coordinator's ruling, on a fresh adversarial review: 9 must-fixes, under 5% chance of a pass, and no bearing on 2027.
  - **Findings:** only 3 independent families exist at Indus shape on open data; cuneiform counts must handle numerals explicitly; Linear B gives 2 draws, not 3.
  - **Record:** `experiments/disguised_tournament/REVIEW.md` and atlas 10b.20.
  - **Next:** family 3, the per-sign type classifier, carrying those lessons in from the start.
- 2026-11-25 **layout_word_division (family 1) progress:**
  - The prereg and code are sealed.
  - The planted scorer check (§5.2) passed: AUC at δ = 0 was 0.50, the false-reject rate 2%, and AUC at δ = 0.20 was 0.96.
  - 97 photos were fetched.
  - The R2 check replaced 8 bad crops by the sealed rule, leaving 258 crops.
  - The label key was hashed (ee1125d) before the raters started.
  - The raters (Opus A, Fable B) are running.
- 2026-11-25 **Plan 12, family 3 (per-sign type classifier) closed at the count gate.** This is the coordinator's ruling, D1 = a.
  - **Count:** 2 labelled families against the 3 required, by a minimum hashed before counting. Linear B fell short at 17,413 clean tokens against 20,000.
  - **Record:** `experiments/sign_type_classifier/CLOSURE.md` and atlas 10b.21.
  - **The wall:** this is the second family stopped by the same wall. Open data has 3 or fewer labelled families at Indus shape.
  - **Next:** family 4's count gate, with its minimum hashed first. Then a fresh Fable re-plan for studies that need no transfer across families.
- 2026-11-25 **Plan 12, family 4 (generative model of sealing content) closed at the count gate.** This was ruled in advance, on the coordinator's pre-authorisation.
  - **Count:** 4 corpora in 3 families, against the 8 corpora in 4 families required. The minimum was hashed before counting.
  - **The wall:** this is the third family stopped by the labelled-corpus wall, so families 2 to 4 are all closed.
  - **Next:** a fresh Fable re-plan for original studies that need no transfer across families.
- 2026-11-25 **layout_word_division (plan 12 family 1): K0 INCONCLUSIVE.**
  - **G2 failed in both rounds,** the main one and the sealed F2 re-run. Blind agents cannot box cuneiform precisely enough: recall 0.13–0.79 and ICC against gold 0.24–0.61, against bars of 0.85 and 0.70.
  - **The scorer itself works:** the planted check gave AUC 0.96 at δ 0.20.
  - **Record-only Dencker AUC** (expert boxes, not blind): 0.66.
  - **The gap route to Indus word division is closed** until expert boxes drawn blind to the readings exist. Atlas 10b.23.
  - **Rater finding:** Opus skips about half the faces. Fable boxes nearly all of them but inaccurately, and its skips rose from 7 to 63 under F2.
  - **All four plan-12 families are now closed.** A Fable re-plan for studies needing no transfer across families is running.
- 2026-11-25 **Fable re-plan (brief 13): copper_format and sealing_crop.**
  - **copper_format stopped at prior art: already established.** Mackay 1938 (p. 368) describes the narrow, inscription-only format. Parpola 2008 publishes the size classes and the 7 obverse-linked picture/sign pairs. The peek is recorded in `experiments/copper_format/PEEK.md`. Whether to close it or keep it as an audit awaits the coordinator.
  - **sealing_crop closed at the count gate:** 63 eligible against 107 needed (atlas 10b.24).
  - **The re-plan's verdict:** open data cannot move the 2027 odds. The only lever is a new excavated archive with Indus stamps beside named sealers.
- 2026-11-25 **copper_format closed as established,** per the coordinator's ruling (a): Mackay 1938 p. 368 and Parpola 2008. It will not be kept as an audit. Atlas 10b.25.
  - **Queued next:** `bilingual_behaviour`, which asks whether Parpola's 7 copper-tablet sign/picture pairs behave alike on seals. It needs no transfer across families.
- 2026-11-25 **bilingual_behaviour closed at the count gate** (atlas 10b.26). 0 of Parpola's 7 pairs are usable, and the minimum is 3 (MINIMUM sha256 cd108774…).
  - The paired reverse signs W749, W341 and W753 are on 0 seals, and W777 on 1. The hare and archer icons are on fewer than 5 seals.
  - Prior art compares the pairs only inside the tablets; no one has tested them on seals.
  - **Next:** split_witness, which may start now that sealing_crop and bilingual_behaviour are both closed.
- 2026-11-25 **split_witness closed at the count gate** (atlas 10b.27). 25 units are eligible (22 two-edition wraps, 3 face-split junctions) against a minimum of 200 (MINIMUM sha256 ff807dc4…).
  - The capacity null has one placement in 99.6% of texts, so its minimum p is about 0.86, and it can never reach 0.01.
  - The brief's 60 face splits collapse to 3 junctions, because moulded tablets repeat one text.
  - All Fable re-plan 13 studies are now closed. The strategy question about non-open levers goes to the coordinator and the owner.

## Indus open-data verdict (2026-11-25, agreed with the coordinator)
Every route we can build on open data has been run to a gate or a kill test, and none leaves an open path to the 2027 bar. The evidence is in atlas 10b.10 to 10b.27.
- **Restoration:** it works only with a lexicon that matches the text at about 90% coverage (`lexicon_ceiling`), and Indus can have no such lexicon.
- **Segmentation from layout:** there are too few line breaks and physical splits (10b.10, 10b.27). The capacity null cannot be tested, and no blind measurer of sign gaps exists (10b.23).
- **Bilingual and anchor routes:**
  - the coin cross-read stopped at 28 names, against 30 needed;
  - the copper-tablet pairs do not occur on seals (10b.26);
  - the unread-sealer shortlist yields one lead, and it names no sealer.
- **Transfer across script families:** stopped at the labelled-corpus wall (10b.20 to 10b.22).
- **Reference class:** no script, read or unread, has Indus's profile (`decipher_reference_class`).

Further open-data work mostly sharpens the reasons for failure. It cannot move the odds; only new primary material can. This is a statement of where the project stands. It is not a paper.

**Levers outside open data, in order of value per effort:**
1. Edge and impression photos of P516366 and P453801. This is cheap, and it checks the shortlist method, but its ceiling is 1 to 3 pairs.
2. An excavated or museum archive of Gulf or Mesopotamian sealed tablets with photographed impressions and named sealers. It is the only lever that could pass 15 anchor pairs. It is slow and uncertain.
3. Human recoding of Indus photographs, to reopen 10b.10, 10b.23, 10b.24 and 10b.27. Its value for 2027 is low, because the lexicon wall stays.

**Plan:**
- lever 1, image requests to the holders;
- lever 2, desk scoping of open sources against the anchor_crossread threshold of more than 15 pairs;
- the local-hands audit, at low priority.
- 2026-11-25 **Lever 1 status.** There are no new sends, because both tablets already have requests out.
  - **P453801:** asked of Owen on 2026-11-17, and of Rositani (the Nisaba editor) and CDLI on 2026-11-23. None has replied. No reminders before the 10-day limit: Owen after 2026-11-27, the others after 2026-12-03.
  - **P516366:** the tablet was repatriated to the Iraq Museum. The SBAH request of 2026-11-24 bounced, and the SBAH official page lists only that address. No verifiable address was found for the CUSAS 40 authors (Sigrist and Ozaki). Stopped per the email rule, with the bounce logged.
  - **P415075** stays a human lead for the owner.
- 2026-11-25 **Started:** lever 2 desk scoping (`experiments/anchor_sources_scope/`) and the local_hands audit (prior art, minimum, gate).
- 2026-11-25 **Lever 2 desk scoping done** (`experiments/anchor_sources_scope/SCOPE.md`). **No already-open source gives more than 15 anchor pairs. Among the sources opened, the count is 0.**
  - **YBC 5447 is not an anchor as published.** Hallo and Buchanan 1965 (AS 16: 199–209, the free ISAC PDF, quotes checked) put it in Type III, the "Tilmun group". On this type the Indus signs, "if present, seem no longer used as such". The sealer is only inferred ("likely to be those of the debtor").
    - This qualifies the `unread_sealer_shortlist` control. YBC 5447 is the one known Gulf stamp on a dated tablet, not a known anchor.
  - **Why the material falls short:** Gulf seals with Indus script survive loose, or as sealings with no text. The Gulf stamps on cuneiform tablets are later Dilmun types, which had largely dropped the script.
  - **The ceiling is a handful of pairs**, even if every request is granted. Getting past 15 needs an unpublished archive.
  - **Owner ask list:**
    1. Laursen (Moesgaard): Gulf impressions on tablets.
    2. Yale: raking-light photos of the YBC 5447 edge.
    3. Parpola: CISI 3.1, West Asian impressions.
    4. Iraq Museum and the Messina editors.
    5. Louvre: Sb 11221, study only.
    6. A library or purchase for Laursen 2010 and 2018 and Lambert 1976.
    Most were already contacted; nobody new was contacted.
- 2026-11-25 **local_hands audit closed at the count gate** (atlas 10b.28; MINIMUM e477f885…). There are 550 dev tokens across 6 variant families, against 1,600 needed; only 2 sites have 30 or more.
  - The neighbour test could not reach power 0.8 at any feasible size, so the paragorth variant claims stay unreplicated. `carver_hands` should cite them as reported, not as established.
  - Finding 2 is unaffected.
  - Four sources were added to the library.
- 2026-11-26 **Yajnadevam email held; Fable asked for the most valuable study today.**
  - Owner: the planned email (96/97 repeats; 6+fish 12/28 vs 7+fish 1/60, both "s" in his key) is too slight to send; reach out only with something meaningful. Counts rerun and committed (`experiments/yj_note_counts`).
  - Fable: run no study today. A blind copper-caption test of his key is dead with his published readings (made with the pictures visible). A mechanical frozen-key version avoids that leak but cannot separate "key wrong" from "legends are not captions", so only a hit is informative (odds about 3%). A same-value substitution test is underpowered (atlas 1.4, 8/80) and confounded by look-alike signs.
  - Fable's best use of the day (no CPU): a two-page gate table for outside experts (each closed route: number needed, number available, material that would reopen it), checked number by number against the ledger by a fresh reviewer. Decision: pending the owner.
- 2026-11-26 **Expert gate table written** (`docs/EXPERT_GATES.md`, coordinator-approved Fable suggestion). One row per closed route: number needed, number available, material that would reopen it. A fresh reviewer checked every number against the atlas and results files: 4 wrong items and 12 overstatements or omissions were found and corrected before commit. Yajnadevam email stays on hold (the coordinator's own draft; the coordinator decides).
- 2026-11-26 **Material watch started** (`experiments/material_watch/`). With every open-data route closed, the useful light work is to notice new primary material early. A weekly watcher checks CDLI Meluhha artifacts (184 at baseline), the photo and impression state of P453801 and P516366 (neither has a photo on CDLI; YBC 5447 is the positive control), and Zenodo Indus records (59). Paper watch already covers new papers.
- 2026-12-08 **Paper-watch triage: neither entry reopens a route.**
  - **Aoudia et al.** The full paper uses 1,058 images from CISI volumes 1 and 2. It withholds the source images, lacks reliable labels separating seals from impressions, and reports no expert validation of reconstructed signs. The main comparison uses synthetic masks and whole-image scores. The masked-region comparison still tests synthetic damage. The paper supplies no new countable impressions for the 107-impression gate, no blind expert boxes for sign gaps, and no catalogue-linked allograph tokens for the 1,600-token gate. [Full paper](https://doi.org/10.5281/zenodo.24938813)
  - **Rahman et al.** The publisher abstract describes 7,284 modern mitogenomes and existing ancient data. The inferred maternal lineages add population-history context. The study supplies no inscriptions tied to named sealers and no evidence that discriminates among candidate languages. The anchor and language routes stay closed. [Publisher abstract](https://doi.org/10.1007/s00439-026-02896-5)
- 2026-12-08 **PR #5 reproducibility audit passed.** The two new preregistration hashes match, both precede results, and the merge preserves the archived A–D aggregates, the committed ledger and the frozen split. All three Run B hash seeds reproduced identical output on this machine at the preregistered master seed. One Run D seed also reran. The archived p and q values for every compared ledger row matched exactly, including round-seal p = 0.000183 and q over all tests = 0.0143 in B and functional-reading p = 0.011 and global q = 0.102 in D. The raw JSON differs from the contributor's archive by eight floating-point values per B rerun and eleven in D. The largest absolute difference was 8.7e-18. Local versions were Python 3.15.2, NumPy 2.5.4, SciPy 1.18.1 and scikit-learn 1.9.1. The 20-seed sweeps remain archived. [PR #5](https://github.com/HarshInvader/open-indus/pull/5)
- 2026-12-08 **Primary-material watch rerun.** CDLI still returns 184 Meluhha records, with no new or changed records and no photos for the two target tablets. YBC 5447 passed the photo control. Screened the new Zenodo records against the gates. No new primary material met a gate. [Material watch report](../experiments/material_watch/reports/2026-12-08.md)
- 2026-12-08 **U5 photo check inconclusive.** The blind reader identified the mirrored duplicate and the different-layout foil, but could not isolate the marks on either of the two original CISI impressions for Mohenjo-daro. M-1822 was unlocated in the two local volumes. The pre-inspection amendment allowed three catalogue-linked excavation plate references. Edited transcriptions alone cannot establish graphic identity or reversal. [U5 photo record](../experiments/u5_photo_check/RESULTS.md)
- 2026-12-08 **G4 already sealed.** F3b specifies the M342 comparison by vessel form, F4b specifies M328 on independently coded offering-scene tablet types, and F5 freezes the three plain-fish shape merge for new material, including CISI volume 3. The full shape-only list stays closed after failing the pre-registered post-1977 ICIT replication. The round-opener version was previously killed. [Sealed rules](prereg/forward_predictions.md) · [Shape-list red team](../experiments/redteam_signlist_shape/RESULTS.md)
