# CLAUDE.md

This repository holds Agent Skills, one folder per skill at the root (`<skill-name>/SKILL.md`,
plus a user-facing `README.md` that `SKILL.md` never references).

- **Installable content only** goes in a skill folder. Evals live outside, in
  `evals/<skill-name>/` (scenarios, fixtures, results), so that installing a skill does not
  copy them.
- Skills are written in English and are autonomous: no dependency on another repository.
  A skill that relies on another skill says so in its README.
- Commits follow Conventional Commits (`feat(<skill>): ...`, `fix(<skill>): ...`,
  `docs(<skill>): ...`, `chore: ...`), in English, and go directly on `main`.
- A change to a skill's behaviour is checked against its evals before it is committed; record
  the results in `evals/<skill-name>/README.md`.
