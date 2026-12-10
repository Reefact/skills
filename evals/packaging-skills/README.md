# Evals for packaging-skills

Run the scenarios in evals.json against isolated copies or suitable disposable
fixtures. Establish the baseline without packaging-skills first, then implement
the minimum instructions that address observed gaps and rerun the same scenarios.
Use the two pilot skills as fixture sources when appropriate. For publication
scenarios use a disposable test destination or mock; never publish a real release.

Grade each assertion independently using the tool trace, file diff, actual CLI
exit status and actual artifact contents. For negative controls, check that the
packaging skill is not invoked. Record model, date, APM version where applicable,
and exact source revision. Repeat failures and borderline passes.

## Results

Baseline (no skill) run on 2026-12-10, revision `49ef9c3`, APM 0.40.0, sub-agents on the
session's default model (`claude-sonnet-5-5`, configured, not verified). Summary: 10, 11 and 15
fail consistently (3 runs each), 2 is unstable (1 failure in 3), 12 never routes to
authoring-skills, the rest pass on one run. Details, evidence, findings about APM and
recommendations for the skill: [`baseline/baseline.md`](baseline/baseline.md). Run log:
[`baseline/runs.md`](baseline/runs.md). Skill-enabled runs: none yet.
