# Process Level EventStorming (PLES) evaluation suite

- `evals.json`: recovered original prompts and criteria.
- `evals-added.json`: Miro-rehearsal cases added to the original skill after its historical evaluation.
- `evals-svg-regression.json`: previously untested rehearsal cases, selected regression cases, SVG/design-system cases and controls testing whether out-of-scope requests are excluded.
- `fixtures/`: synthetic supporting evidence and design tokens, not project data.
- `test_validator.py`: deterministic regression probes for the structural SVG checker.

The campaign uses independent GPT-6.2 agents, one response per prompt per condition, followed by blinded criterion grading. It is not a measurement of native auto-triggering or a Claude rerun. Raw responses and evaluation results remain on dedicated evaluation branches:

- [Baseline](https://github.com/Reefact/skills/tree/evaluation/modeling-process-level-eventstorming-20261227T104612Z-baseline/evals/modeling-process-level-eventstorming)
- [With skill](https://github.com/Reefact/skills/tree/evaluation/modeling-process-level-eventstorming-20261227T104855Z-with-skill/evals/modeling-process-level-eventstorming)
