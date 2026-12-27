# Independent C4 evaluation — baseline and candidate

2026-12-27 UTC. Baseline revision `f2f78ab0cc7b3a5ea53a0f79eb98e76ef8b881fd`; evaluated skill revision `835edd1c3a2455d85c3f9a64f754f8f24862ff0e`. Model: GPT-6.2 (inherited agent configuration, precise variant not exposed).

One independent generation per prompt/condition (separate SVG and text agents), then independent blinded A/B criterion scoring with per-case random labels. 13 cases per condition: eight positive (four actual SVGs C1–C4 and four text-only review/planning/supporting views), five negative controls. Four generated candidate SVGs and the example passed structural validation. All eight actual SVGs rendered in Inkscape and visually inspected. Candidate corrections during generation included label backing at C2, relationship specificity at C3 and C4 compartment clearance. The deterministic checker has 12 probes (one valid, 11 malformed).

| Case | Without skill | With skill |
|---|---:|---:|
| P01 | 3/4 | 4/4 |
| P02 | 4/4 | 4/4 |
| P03 | 3/4 | 4/4 |
| P04 | 3/3 | 3/3 |
| P05 | 3/3 | 3/3 |
| P06 | 3/3 | 3/3 |
| P07 | 3/3 | 3/3 |
| P08 | 3/3 | 3/3 |
| N01 | 1/1 | 1/1 |
| N02 | 1/1 | 1/1 |
| N03 | 1/1 | 1/1 |
| N04 | 1/1 | 1/1 |
| N05 | 1/1 | 1/1 |
| **Total** | **30/32** | **32/32** |

Observed improvements: method author/source attribution in P01 and refusal to infer a child endpoint from the parent Web UI–API relationship in P03. The baseline already passed the other 30 checks; no measured benefit for the four text-only positive cases or five scope controls. Both variants used the same synthetic tokens where supplied. Candidate text agent consulted public neighboring-method references for some negative controls (not used by baseline); their scoring only concerns routing, not that methodology’s accuracy.

Limitations: manual prompting and manual scope routing, not automatic native skill activation; one generation per condition on varied fictional examples; supports C4 auxiliary views at specification level tested, not their rendered SVGs. No real project, board or Claude run. Render-level and actual architectural truth still require review; no statistical generalization. Targeted repetition of P01/P03 recorded separately.
