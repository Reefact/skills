# Targeted independent repetition — 2026-12-27

Candidate: `835edd1c3a2455d85c3f9a64f754f8f24862ff0e` (unchanged skill). Model: GPT-6.2 session model (exact variant not exposed). A fresh generator used the original prompts and provided fixture without access to previous outputs or grades. A separate blind reviewer inspected the SVG markup and rendered PNGs using the original rubrics.

| Case | Assertions passed | Improvement reproduced |
| --- | ---: | --- |
| P01 | 4/4 | C4 methodology and DS provenance |
| P03 | 4/4 | Parent relationship retained without inventing target component |
| Total | 8/8 | Both |

Both SVGs passed the structural validator and were visually inspected after corrections. PNGs are not committed; render the native SVGs to reproduce inspection. See [raw outputs](retest/), [prompts](retest-campaign.json) and [grades](retest-grades.json).

This is a targeted repeat of the two differentiating scenarios, not another full campaign or a repeat baseline. One generation per case; manual invocation, not native trigger testing; no Claude run. No claim of statistical significance.
