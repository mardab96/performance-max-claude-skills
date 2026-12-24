---
name: brand-cannibalization-audit-pmax
description: Measures branded-query overlap in a Performance Max campaign and compares it with brand Search without claiming that observed overlap proves incrementality. Use when PMax ROAS looks strong but total account revenue has not moved, or when deciding whether to investigate brand exclusions.
---

# Brand cannibalization audit

Shared quality bar: `../references/pmax-output-standard.md`. All numbers cited here
live in `../references/pmax-thresholds.md`.

## Use this skill when

PMax reports a healthy CPA or ROAS while blended account performance is flat,
or a brand Search campaign is running alongside PMax and nobody has checked
whether PMax is reporting on branded demand. This skill finds **overlap**, not
causality: an observed branded PMax conversion does not prove that brand Search
would have won it, and a CPA gap does not price incremental revenue.

## Required input

- The PMax search terms report, if available. This is the preferred source:
  it carries actual triggering queries. Ask for it first.
- PMax Insights, Search categories tab, as the fallback when the search terms
  report is not available.
- Brand Search campaign: spend, conversions, CPA, over the same date range.
- Total PMax spend and conversions for that range.
- The brand name and any obvious misspellings or variants.
- The conversion actions included by each campaign and the explicitly stated
  CPA basis for both sides. Without the same basis, do not compare CPAs.

If neither source is available, stop and say so. Every number in this skill
derives from one of them, and which one it came from changes how firm the
answer is. Say which you used, every time.

## Analysis workflow

1. Confirm the date ranges match across all inputs. A mismatch invalidates
   every comparison below; say so and stop rather than adjusting silently.
2. If you have the search terms report, mark branded queries and sum their
   actual conversions. This measures reported branded-query overlap. It does
   not show which campaign would have won without the other one.
3. If you only have Search categories, mark branded categories and be honest
   about what that gives you: a count of category labels, not a conversion
   share. Nine branded categories out of thirty-one does not mean 29% of
   conversions, because one category can carry most of the volume. Report the
   label count as a label count and say the conversion share is unknown.
4. Compare brand Search CPA against PMax CPA on the same conversion basis.
   This is a diagnostic comparison, not proof of cannibalization. PMax CPA
   computed on purchases only against brand CPA computed on all conversions is
   not a comparison and fires `brand.cpa_gap_flag` falsely. Pick one basis,
   apply it to both, and say which you picked. Write "CPA on all primary
   conversions" or "CPA on purchases", never the shorthand.
5. Check `brand.overlap_flag` and `brand.cpa_gap_flag`. Either supports an
   **overlap candidate**; both make the reporting case stronger. Neither
   establishes what would have happened without PMax.
6. State the decision trade-off precisely. Brand exclusions apply to Search,
   Shopping and YouTube search inventory. A reported PMax ROAS decline after
   an exclusion can be a reporting-mix change, a delivery change, or both. Read
   total primary conversions, revenue or qualified outcomes against a
   predeclared comparison before calling that change a win or loss.

## Decision rules

- Measured branded share above `brand.overlap_flag` with an active brand Search
  campaign -> `approval_needed` to test a brand exclusion or holdout. State
  that this is an overlap candidate, not a proven incremental effect, and name
  the outcome that will settle the decision.
- Brand Search CPA below `brand.cpa_gap_flag` relative to PMax CPA on the same
  conversion basis -> report the cheaper observed route. State the basis before
  quoting the ratio. Do not multiply branded PMax conversions by the CPA
  difference as money "left on the table": attributed outcomes are not a
  counterfactual.
- No brand Search campaign running -> `approval_needed` to decide where brand
  demand should be bought before considering exclusions. Do not recommend
  exclusions as a default.
- Campaign under `conversion.volume_floor` -> report the categories, refuse the
  CPA comparison, and say the sample cannot carry it.

## Output format

Open with one line: is there an overlap candidate, what evidence supports it,
and what the data cannot establish.

| Finding | Evidence | Estimated scale | Recommendation | Confidence |
|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up case, not a real account.

Input: PMax spend 42,000, 610 primary conversions, CPA on all primary
conversions 68.85. Brand Search spend 3,100, 148 primary conversions, CPA
20.95. Both sides on the same basis, stated up front. No search terms report supplied;
Search categories show 9 of 31 categories carrying the brand name.

Reading: 9 of 31 is a count of category labels, not a conversion share.
`brand.overlap_flag` measures branded conversions from the search terms report,
so with labels alone it is uncomputed. The label count is a reason to look,
nothing more. One branded category could hold most of the branded volume or
almost none. Brand CPA at 20.95 is 30% of PMax CPA on the same basis, below
`brand.cpa_gap_flag`, so brand Search is the cheaper observed route on this
definition. That does not prove it would have received PMax's attributed
conversions.

Output: "Overlap candidate: reporting concern, size unknown." The cheap
comparison is real, but it does not show the counterfactual. The share of PMax
conversions that is branded cannot be stated from category labels, so the next
step is the search terms report. If it confirms enough branded conversions to
cross the flag, predeclare a test: the exclusion, dates, brand Search coverage,
primary outcome and a no-change comparison. Brand exclusions remain
`approval_needed`. Read total primary conversions or revenue as well as PMax
ROAS before calling any post-test change a win or loss.

## Guardrails

- Never present branded overlap as exact when the source is categories rather
  than the search terms report.
- Never present observed overlap, a CPA gap, or a post-exclusion ROAS change as
  proof of incrementality.
- Never recommend exclusions without stating the measurement plan and the
  reported-ROAS consequence.
- Never recommend exclusions when no brand campaign exists without an explicit
  business decision about where the demand should land.
- Do not add or remove exclusions. This skill produces a decision, not an edit.
