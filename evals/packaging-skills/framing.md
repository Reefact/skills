# Framing: packaging-skills

Status: maintainer-approved design, qualification pending (2026-12-10).

## Scope

Producer lifecycle for existing Agent Skills: Configure, Validate, Pack, Test, Publish.
Modes are independently usable and composable within the requested scope. The core is
backend-neutral; APM is the only initial backend, documented in a linked reference.
No speculative adapters or executable abstractions. Authoring and behavioral evaluation
belong to authoring-skills; consumer-only installation is not producer packaging.

## Approved design

- A human may explicitly arbitrate behavioral failures, incomplete test coverage or
  unverified additional compatibility, after receiving evidence and risks. Technical
  validity, candidate identity, available version, known destination and publication
  authorization cannot be waived. Never fabricate arbitration or change eval verdicts.
- Recommend version changes with a rationale; only apply an explicitly approved version.
  Never overwrite a published version.
- Configure minimally and idempotently; keep build and install output isolated.
- Distinguish structural, behavioral, candidate-content and installation validation.
- Keep backend commands, layouts and constraints in references; add scripts only on evidence.
- Compose modes only within the requested scope; preparing is not publishing.
- Publish exactly the tested candidate; record identity, backend version, validation
  evidence, arbitration and destination. Changed content invalidates affected evidence.
- Pack prepares a distributable candidate, which can be immutable source or an archive
  depending on the selected backend and distribution. No universal ZIP requirement.

## Qualification

Baseline: 15 scenarios, source 49ef9c358c8c62054c86aa85829b14becf11da45,
preserved on evaluation/packaging-skills-20261210T074805Z. The updated assertions
and scenarios 16–20 exercise the approved design; do not pretend they were in the baseline.
Keep historical results unchanged. Pilot skills: cold-read-document and
authoring-decision-records. Use isolated fixtures and never publish real releases in evals.
Verify positive fixtures before running; report unexercised capabilities separately.
