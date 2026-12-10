# Framing: packaging-skills

Status: proposed evaluation baseline, before skill implementation.

## Scope

The producer-side lifecycle for an existing Agent Skill: configure, validate, pack,
test, and publish. The common process does not depend on a package technology.
Backend-specific formats, commands, compatibility and release rules belong to
a separate adapter. Microsoft APM is the first and only supported backend in the
initial scope. Do not implement speculative adapters.

The existing authoring-skills skill owns authoring quality and behavioral evaluations.
Packaging verifies evidence but does not silently rewrite the source skill or its
behavioral tests. Consumer-only installation is out of scope except for smoke tests
of a producer's candidate artifact.

## Invariants

- No invented manifest syntax, commands, artifact, test result or publication result.
- No destructive changes, unrelated source modifications or silent version bumps.
- No publication or remote release action unless explicitly requested and release
  gates are satisfied; existing immutable releases are not overwritten.
- An unsupported backend or unavailable tool is reported rather than simulated.
- Build evidence, installation evidence and behavioral evidence are distinct.

## Initial architecture

A short routing SKILL.md for the common modes, plus a linked technology-specific
reference for APM. Add scripts only when they remove a demonstrated source of
nondeterminism. Keep evals outside installable content.

Pilot inputs: cold-read-document (standalone) and authoring-decision-records
(dependency and bilingual resources). Test in disposable copies; never publish
real releases from evals.

## APM source references for adapter authoring

Initial discovery on 2026-12-10 (search excerpts only; full reading and CLI
verification required before implementation):

- https://microsoft.github.io/apm/producer/create-a-package/
- https://microsoft.github.io/apm/producer/pack-a-bundle/
- https://microsoft.github.io/apm/consumer/install-packages/
- https://microsoft.github.io/apm/consumer/deploy-a-bundle/

Exact commands and supported versions must be checked against the actual tool.
