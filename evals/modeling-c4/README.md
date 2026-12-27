# C4 modeling evaluation

- `evals.json`: 13 pre-defined prompts and assertion rubrics (8 positive, 5 negative controls).
- `fixtures/docs/design-system/tokens.json`: fictional design system used for two SVG cases.
- `test_validator.py`: 12 structural probes (one valid, 11 deliberately invalid).

The initial independent GPT-6.2 agents generated one response per prompt per condition. A separate blinded reviewer scored each assertion, including the actual SVG renders. **32/32 with the skill vs 30/32 without.** All four candidate SVGs passed the structural checker. The differences were methodological attribution and refusing to infer a child endpoint when evidence only described the parent container. Negative controls and four text-only cases passed in both conditions; these manually routed requests do not measure native automatic triggering. Supporting landscape, deployment and dynamic diagrams were specified in text, not rendered. No Claude run.

Raw outputs, per-assertion proof and reports are archived in the evaluation branches:
- [Baseline — report](https://github.com/Reefact/skills/blob/e4d66578d461798a3feb328089aa70b6134ef632/evals/modeling-c4/evaluation-report.md)
- [With skill — report](https://github.com/Reefact/skills/blob/7d7b421a502439ec2ec6403e3a4fe2e0acb071b9/evals/modeling-c4/evaluation-report.md)

A fresh independent generation and blind review repeated the two differentiating SVG scenarios (P01/P03): **8/8 assertions passed**, reproducing both improvements. This is not a second full campaign. [Targeted repetition — report](https://github.com/Reefact/skills/blob/9a48dedb7c4005ceb87a81b048695d8e92ae7e8b/evals/modeling-c4/retest-report.md).
