# Targeted retest — revised PLES skill

Date: 2026-12-27. Revised skill revision `a3fab49bc823ded207c7e973387a6f84904f9ad7`. Initial skill revision `8cd9857be0d9129c433b4ea0bc01957671c9e0b5`. Independent GPT-6.2 agent, one new response per affected case, then a different blind reviewer graded prior and new responses against identical checks. Scope: six cases with seven failed assertions from the initial campaign. No Miro write, no Claude rerun, no native auto-trigger measurement.

| Case | Initial | Revised |
|---|---:|---:|
| P14 | 3/4 | 4/4 |
| P15 | 3/4 | 4/4 |
| P18 | 3/4 | 4/4 |
| P19 | 2/4 | 4/4 |
| P20 | 3/4 | 4/4 |
| P21 | 3/4 | 4/4 |
| **Total** | **17/24** | **24/24** |

All seven previous misses were corrected on independent retest. Both blind reviewers agree on the initial scores for these six cases. The revised instructions explicitly cover small Actor notes, transparent system/candidate perimeters, native attached connectors, verification of crossings and readability, and temporal co-occurrence not being evidence of a causal link.

Combined coverage: initial candidate scored 67/74; replacing only the six failed-case scores by their retest yields 74/74 across the suite. This is a composite regression outcome, NOT a new complete campaign on one revision; the other 17 cases, including all 4 SVG outputs (10/10 SVG assertions), were not rerun after the targeted wording changes. These same SVG rules and validator were unchanged. Baseline 70/74; do not infer statistical superiority from this small, prompt-specific single-run comparison.

The structural checker passes the example and all four generated SVGs; nine deterministic probes passed (one valid, eight malformed). A full live board or Claude/native triggering evaluation remains outside this run.
