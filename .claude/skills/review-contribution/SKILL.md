---
name: review-contribution
description: Review, reply to and merge outside pull requests to Open Indus. Use when asked to check, review or merge PRs or contributions. Follows docs/REVIEWING.md.
---

# Review contributions

The policy is `docs/REVIEWING.md`. This is the procedure.

1. **List open pull requests.**
   - Run `gh pr list -R HarshInvader/open-indus --state open`.
   - Fetch each head: `git fetch origin pull/<N>/head:refs/prs/<N>`.
2. **Run the mechanical checks** for every pull request:
   - `git log origin/main..refs/prs/<N>`: the seal commit comes before the results commit.
   - `git diff --name-status origin/main...refs/prs/<N>`: files touched.
   - Each new `HASHES.txt` line matches `git show refs/prs/<N>:<path> | shasum -a 256`.
   - Look for duplicate claims of the same task.
3. **Read the code** in full. Stop and ask in the review if it uses the network, writes outside its folder, or touches `.github/workflows/` unsafely.
4. **Reproduce** in `git worktree add /tmp/prrev_<N> refs/prs/<N>`:
   - Run with `nice -n 20 .venv/bin/python -I`, one process at a time.
   - Symlink missing ignored data read-only.
   - Compare against `results.json`. Remove the worktree afterwards.
   - Several pull requests can be reviewed by parallel subagents, one or two each. Each subagent gets this skill and docs/REVIEWING.md and reports: verdict, claimed vs reproduced numbers, prereg check, method problems, files outside its folder, one-line meaning.
5. **Decide**: merge, changes requested, or not merged (docs/REVIEWING.md section 5).
6. **Merge** the accepted ones locally:
   - On `main`, run `git merge --no-ff refs/prs/<N> -m "Merge PR #<N>: <title> (by @<login>)"`.
   - Check that `grep -c '^<<<<<<<' docs/prereg/HASHES.txt` prints 0.
   - Push with the HarshInvader token.
   - Move ledger rows, rerun `scripts/audit_paper_numbers.py`, close claim issues.
7. **Reply to every pull request** with `gh pr comment <N> --body-file <file>`:
   - Thank the contributor.
   - Give the outcome first, then the reproduced numbers, then numbered changes or caveats.
   - Use plain words and no emoji.
   - Never include the maintainer's personal name, email or local paths.
8. **Report to the maintainer** in a table: PR, author, outcome, key numbers, what is waiting on whom.
