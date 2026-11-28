# How we review contributions

Every pull request gets a reply. A result is merged only if it reproduces and follows the rules in [CONTRIBUTING.md](../CONTRIBUTING.md). If something is wrong, we say exactly what to change and leave the pull request open.

Maintainers and their agents run the steps below in order. The agent version of this procedure is the `review-contribution` skill in `.claude/skills/review-contribution/SKILL.md`.

## 1. Safety first

Contributed code is untrusted until it has been read.

- Read every changed script in full before running anything.
- Do not run code that uses the network, writes outside its own `experiments/<area>/` folder or `/tmp`, or does anything unexplained. Ask about it in the review instead.
- Changes to `.github/workflows/` must keep `permissions: contents: read`, trigger on `pull_request` (never `pull_request_target`) and use no secrets.
- Run in a separate git worktree with `nice -n 20`, one process at a time, and `.venv/bin/python -I`.
- No corpus files, catalogue scans or page images (see [LICENSING.md](../LICENSING.md)), and no personal data or local machine paths.

## 2. Mechanical checks

- Each new line in `docs/prereg/HASHES.txt` matches the SHA-256 of its file at the pull request's head. `scripts/check_prereg_hashes.py` checks this.
- The seal is in its own commit, before the commit with results.
- `HASHES.txt` only grows. No sealed line is edited or removed.
- Files stay in the contributor's own `experiments/<area>/` folder, plus their prereg file, their `HASHES.txt` lines and ledger rows. Edits to maintainer files (`corpus/`, `experiments/ledger/`, `scripts/`) need a reason in the description.
- The task was claimed in an issue. If two people did the same task, the first claim wins and the second is offered a place as an independent replication.

## 3. Reproduce

- Rerun the code from a clean worktree. Missing ignored data is symlinked read-only from the maintainer checkout.
- Compare the key numbers with `results.json` and `RESULTS.md`. Byte-identical output is the best case. Any difference is reported with both values.
- Runs over about 20 minutes are rerun with fewer seeds if the script allows, and the review says so.

## 4. Method

Check each result against the rules of evidence:

- Counts on distinct texts, not objects.
- Built on the working split and tested once on held-out texts. Nothing tuned on held-out texts.
- A fair null that keeps sign frequencies, text lengths and sites.
- A planted control that actually plants something and shows the method finds it. A control that only redraws from the test's own rates is weak.
- The analysis follows the sealed plan. Anything decided after seeing results is labelled post hoc.
- A tool that scores keys or readings is also tried on a key fitted to the corpus, to check that fitting alone cannot pass it.

## 5. Decide and reply

Every pull request gets one of three outcomes, with a reply that starts with the outcome and thanks the contributor:

| Outcome | When | The reply says |
|---|---|---|
| Merge | It is safe, it reproduces and its method holds | what we reproduced, any caveats we will carry into the results |
| Changes requested | It is fixable | each change, numbered, and why. Leave it open. |
| Not merged | It duplicates claimed work, breaks a rule that cannot be fixed, or is unsafe | why, and what would make it useful, for example as a replication |

Write the reply in plain words, conclusion first, and quote the reproduced numbers.

## 6. Merge

- Merge locally with `git merge --no-ff`, so that several pull requests can go in together. `.gitattributes` union-merges `HASHES.txt`, so parallel seals do not conflict. Check that no conflict markers are left.
- Push to `main`. GitHub marks the pull request as merged.
- Move rows from a contributor's `ledger_rows.csv` into `docs/test_ledger.csv` and rerun `scripts/audit_paper_numbers.py`.
- Close the claim issue, and credit the contributor in the release notes.
