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

No baseline or skill-enabled run has been performed yet. Fixture setup and tool
availability must be recorded before execution.
