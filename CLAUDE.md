# CLAUDE.md

This repository holds Agent Skills, one folder per skill at the root (`<skill-name>/SKILL.md`,
plus a user-facing `README.md` that `SKILL.md` never references).

- **Installable content only** goes in a skill folder. Evals live outside, in
  `evals/<skill-name>/` (scenarios, fixtures, results), so that installing a skill does not
  copy them.
- Skills are written in English and are autonomous: no dependency on another repository.
  A skill that relies on another skill says so in its README.
- Commits follow Conventional Commits (`feat(<skill>): ...`, `fix(<skill>): ...`,
  `docs(<skill>): ...`, `chore: ...`), in English, and go directly on `main`, except for
  evaluation runs as described below.
- A change to a skill's behaviour is checked against its evals before it is committed to
  `main`. Record only reviewed and approved evaluation summaries in
  `evals/<skill-name>/README.md` on `main`.

## Evaluation runs

- For every agent-run evaluation, including baseline evaluations, create exactly one new
  branch from the revision being evaluated, before starting the run. Use
  `evaluation/<skill-name>-<run-id>`, where `<run-id>` is a UTC timestamp in
  `YYYYMMDDTHHMMSSZ` format (append a unique suffix if necessary to avoid a collision).
  A new independent run gets a new branch, even when evaluating the same skill or model.
- The branch represents the entire run, not an individual scenario or sub-agent. Run
  scenarios in isolated environments as required; the orchestrating agent consolidates
  all scenario results, assertion-level evidence, reruns and the overall report into that
  single branch, under `evals/<skill-name>/`.
- Record the run identifier, date, model, evaluated revision, scope (including whether it
  is a baseline), scenario and assertion outcomes, execution evidence, limitations and
  recommendations. Preserve failed attempts and reruns rather than replacing them with
  successful results. Identify any uncommitted candidate changes evaluated.
- Commit and push the evaluation results to the run branch using Conventional Commits.
  Do not change the skill as part of an evaluation run or commit evaluation outputs to
  `main`. Do not merge the evaluation branch automatically or open a pull request unless
  explicitly requested.
- Keep raw outputs and execution evidence on the evaluation branch. Only after explicit
  review and approval may a curated evaluation summary and separately approved skill
  changes be integrated into `main`. Do not merge the entire evaluation branch merely to
  record its conclusions.
