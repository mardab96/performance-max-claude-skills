# Changelog

## [1.1.1] - 2026-12-24

### Fixed
- Both scripts now stop instead of guessing when a number has a mark they do not know, such as an Arabic decimal mark. Before, `12.50` written that way was read as 1250.
- `variance_check.py` also stops when one column has both `950` and `1.100`, because the dot then separates thousands. Before, `1.100` was read as 1.1. Export your file without the dot.

## [1.1.0] - 2026-10-12

Refresh.

### Changed
- README install block no longer copies repo-only files into `~/.claude/skills`.
- Invariants cited by 3 skills, the full-audit example and `references/pmax-output-standard.md` are stated in place.
- 15 worked examples labelled as illustrative.
- Spend-concentration and variance helpers now stop on blank or invalid required export values instead of reading them as zero or silently excluding them.
- 2026-12-24: the spend-concentration helper leaves out only the export's own totals row. A product whose name starts with "Total" is counted.
- Includes the 1.0.1 fix below, carried over on 2026-12-23.

### Renamed
- `references/thresholds.md` is now `references/pmax-thresholds.md` and `references/output-standard.md` is now `references/pmax-output-standard.md`, because other packs ship files with the old names and a shared install overwrote one with another. Skills, helpers, README, AGENTS and the validator cite the new names; the values and wording are unchanged.
- Upgrading: before deleting a `thresholds.md` or `output-standard.md` already in `~/.claude/skills/references/`, check which pack it came from (compare with each cloned pack, for example with `shasum`). Nothing here deletes the old ones for you.

## [1.0.1] - 2026-12-23

### Fixed

- What Google says about the Learning status, checked against
  [its help page](https://support.google.com/google-ads/answer/13020501).
  Budget changes never trigger it. A significant change to the conversion goals
  or actions does. It never lasts more than 7 days, and results usually settle
  in 1 to 2 conversion cycles.
- The 3-week wait (`learning.duration`) was labelled as Google's number. It is
  our own rule of thumb, and it now says so. The value is unchanged.

## [1.0.0] - 2026-08-04

First public release. 15 skills.

### Added

- Five skills carried over from the original five-skill guide published
  2026-07-07: brand cannibalization, conversion signal quality, spend exposure
  and placement waste, asset group structure, scaling and learning-phase
  guardrail.
- Ten new skills: brand exclusions coverage, asset coverage completeness,
  audience signal and search themes, product spend concentration, listing
  group segmentation, product feed blockers, new customer acquisition goal,
  PMax versus Shopping comparison, post-change readout, weekly readout.
- `references/thresholds.md` as the single home for every number in the pack,
  each tagged `[platform guidance]` or `[heuristic]`. Skills cite keys rather
  than restating values.
- `references/output-standard.md` with shared evidence labels, decision labels
  and the required `What this could not see` section.
- `scripts/spend_concentration.py` and `scripts/variance_check.py` for the two
  skills where eyeballing the arithmetic produces disagreement between runs.
- `examples/` with a full worked audit and the sample exports its numbers come
  from.

### Changed from the original five

- Every skill now carries decision rules with unit-bearing thresholds. The
  original five relied on judgement without stated criteria in four of five
  cases, which meant two runs on the same export could reach different
  verdicts.
