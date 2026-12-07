# Seeded good-first-issues for reel-clipfind

These are real, small, scoped issues to file on GitHub once the repo
exists. File them one at a time (not all at once), label each
`good first issue`, and keep each one finishable in a single PR.
Do not file fake issues — each of these is a genuine gap in the
package as shipped in v0.1.0.

1. **Configurable reel-band bonus** — windows in the 20–30s band get
   a fixed +1.0 bonus in `_heuristic_rank`. Add a `band_bonus`
   parameter (default 1.0) to `find_clips` and a `--band-bonus` CLI
   flag, with a test.
   Labels: `good first issue`, `enhancement`.
2. **Hook words should be counted once per word, not per occurrence
   in the first 8 words** — `score_text` counts every hook word in
   the first 8 words, so repeating "stop stop stop" inflates the
   hook score. Decide whether repeats count, add tests, and document
   the choice.
   Labels: `good first issue`, `bug`.
3. **Conflict words are defined but never scored** — `CONFLICT_WORDS`
   exists in `clipfind.py` but no score uses it. Add a conflict
   component to the scores (or remove the set), with tests and a
   README row.
   Labels: `good first issue`, `enhancement`.
4. **A second hand-written example transcript** — add a second
   example (a cooking or fitness video, 6–8 segments, ~90 seconds)
   that the README example can point at, with a test that it ranks
   at least one clip.
   Labels: `good first issue`, `documentation`.
5. **CLI should validate min <= max** — today
   `--min-seconds 60 --max-seconds 15` silently finds no window and
   errors "no clip window fits". Validate the flags up front and
   print a plain error, with a test.
   Labels: `good first issue`, `bug`.
6. **Clip titles should not cut a word in half** — `title` is
   `hook[:80]`, which can split a word at the boundary. Trim to the
   last space before 80 characters, with a test.
   Labels: `good first issue`, `enhancement`.
7. **`--summary` should show the reason, not just the title** — the
   summary line prints id, times, scores and title. Add the clip's
   `reason` on the same line (or a second line), with a test.
   Labels: `good first issue`, `enhancement`.
8. **Segments out of order should not break ranking** — `find_clips`
   assumes segments arrive sorted by start time. Sort them by start
   (or raise a plain error), with a test using a shuffled transcript.
   Labels: `good first issue`, `bug`.
