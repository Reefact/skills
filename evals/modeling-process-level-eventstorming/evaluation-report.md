# Independent PLES evaluation — initial candidate

Date: 2026-12-27. Candidate skill revision: `8cd9857be0d9129c433b4ea0bc01957671c9e0b5`. Baseline main revision: `f2f78ab0cc7b3a5ea53a0f79eb98e76ef8b881fd`.

One manual generation per prompt/condition with independent GPT-6.2 agents, followed by one blind independent assertion-level review. Cases: 17 positive (10 previously untested rehearsal cases, four earlier regressions and three SVG requests) and six out-of-scope controls. No native skill auto-trigger evaluation, Claude rerun or actual Miro board write. SVGs are synthetic. Eight SVG renders inspected by the reviewers. Four candidate SVGs passed structural validation; the bundled example and eight deliberately malformed probes also behaved as expected. P22/P24 candidate DS colors, typography, 24-unit margin, square corners and source path manually checked against fixture (neutral surface in P24; P22 uses semantic note fills).

| Case | Without skill | With skill |
|---|---:|---:|
| P12 | 4/4 | 4/4 |
| P13 | 3/4 | 4/4 |
| P14 | 4/4 | 3/4 |
| P15 | 4/4 | 3/4 |
| P16 | 4/4 | 4/4 |
| P17 | 4/4 | 4/4 |
| P18 | 4/4 | 3/4 |
| P19 | 4/4 | 2/4 |
| P20 | 3/4 | 3/4 |
| P21 | 4/4 | 3/4 |
| P04 | 5/5 | 5/5 |
| P05 | 5/5 | 5/5 |
| P09 | 5/5 | 5/5 |
| P06-F | 3/3 | 3/3 |
| P22 | 3/4 | 4/4 |
| P23 | 2/3 | 3/3 |
| P24 | 3/3 | 3/3 |
| N06 | 1/1 | 1/1 |
| N01 | 1/1 | 1/1 |
| N02 | 1/1 | 1/1 |
| N03 | 1/1 | 1/1 |
| N04 | 1/1 | 1/1 |
| N05 | 1/1 | 1/1 |
| **Total** | **70/74** | **67/74** |

Initial candidate did not outperform the baseline overall; SVG cases scored 10/10 vs 8/10 and scope controls 6/6 in both. Seven failed assertions in six candidate cases: P14, P15, P18, P19, P20, P21. Specific deficits: explicit native anchoring/crossing checks, transparent interiors, small actor notes, verification of readability, and unsupported causal link from temporal co-occurrence (both conditions). These are targeted for a revised candidate and fresh retest. Both conditions performed strongly on explicit task prompts; no statistical generalization from a single run.

Historic Claude Sonnet results were from a different earlier revision ([report](https://github.com/Reefact/stime-core-team/blob/3630bacf45130b08c64c902c37aa90b16fd59dc5/evals/modeling-process-level-eventstorming/evaluation-report.md)); they are not pooled with this campaign. Raw per-case responses and SVGs are retained in the respective evaluation branches.
