# C4 modeling evaluation

- `evals.json`: 13 pre-defined prompts and assertion rubrics (8 positive, 5 negative controls).
- `fixtures/docs/design-system/tokens.json`: fictional design system used for two SVG cases.
- `test_validator.py`: 12 structural probes (one valid, 11 deliberately invalid).

The initial independent GPT-6.2 agents generated one response per prompt per condition. A separate blinded reviewer scored each assertion, including the actual SVG renders. **32/32 with the skill vs 30/32 without.** All four candidate SVGs passed the structural checker. The differences were methodological attribution and refusing to infer a child endpoint when evidence only described the parent container. Negative controls and four text-only cases passed in both conditions; these manually routed requests do not measure native automatic triggering. Supporting landscape, deployment and dynamic diagrams were specified in text, not rendered. No Claude run.

Raw outputs, per-assertion proof and reports are archived in the evaluation branches:
- [Baseline — report](https://github.com/Reefact/skills/blob/evaluation/modeling-c4-20261227T134600Z-baseline/evals/modeling-c4/evaluation-report.md)
- [With skill — report](https://github.com/Reefact/skills/blob/evaluation/modeling-c4-20261227T135000Z-with-skill/evals/modeling-c4/evaluation-report.md)

A fresh targeted run repeats the two differentiating SVG scenarios (P01/P03) in its own branch.
