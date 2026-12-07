# Changelog — reel-clipfind

All notable changes to this project are documented here. Dates are in
UTC as recorded in the commit history on `main`.

## [0.1.0] — 2026-12-07

First release.

### Added

- Heuristic clip ranking from transcripts: `find_clips` and
  `score_text` rank the best clip windows in a long video by hook,
  emotion, value, and shareability. Each clip has start and end times,
  a title and hook, scores, a retention estimate, and the transcript
  text it is based on. Every clip cites its transcript lines — a clip
  with no transcript evidence is never returned. No model, no network,
  no key, no account. Pure Python, no dependencies.
- CLI `reel-clipfind`.
- Example `examples/transcript.json` (8 segments, 96 seconds, about
  index funds and saving).
- Tests: `tests/test_clipfind.py`.
- GitHub Actions CI workflow running the tests.
- Documentation: README, CONTRIBUTING, CODE_OF_CONDUCT,
  GOOD_FIRST_ISSUES, bug-report and feature-request issue templates,
  MIT LICENSE.
