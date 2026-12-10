---
name: packaging-skills
description: Configures, validates, packs, tests and publishes existing Agent Skills for a selected package backend. Use for producer-side package preparation, distribution candidates, installation smoke tests and releases. Skill creation and consumer-only installation are outside its scope.
---

# Packaging skills

Package the existing skill without changing its behavior. Distribute exactly the
candidate that was checked.

## Select the scope and backend

Identify the skill, requested mode(s), backend and distribution format. Use existing
approved configuration where unambiguous. For APM, read [references/apm.md](references/apm.md).
If the backend, format or required input is unknown, ask for it; do not substitute a
different one. Report missing tools or permissions; do not simulate success.

| Mode | Output |
| --- | --- |
| Configure | Minimal valid package configuration |
| Validate | Read-only evidence and readiness assessment |
| Pack | Identifiable distributable candidate (source revision or built artifact) |
| Test | Isolated installation evidence for that candidate |
| Publish | Confirmed release to the authorized destination |

Compose modes when requested, not by default. Preparing a release can include
Configure, Validate, Pack and Test, but never authorizes Publish or a remote write.
Validate alone does not build, install or modify files. Configure alone does not
build or install. Route skill creation and behavioral evaluation to authoring-skills
when available. Consumer-only installation is not this workflow.

## Configure

Inspect existing configuration, resources and dependencies first. Preserve approved
metadata, dependency references and target choices; change only necessary invalid
or missing fields. A valid configuration is left byte-identical on repeated runs.
Do not invent backend options. Keep generated build and consumer files outside the
source tree in isolated temporary state; preserve user changes.

Recommend a version when useful, using change impact and the backend's versioning
rules. Explain the recommendation; apply a new version only when the user explicitly
provides or approves it. On a conflict, report it and propose or ask for another version.
Never overwrite, delete or move a published version.

## Validate, Pack and Test

Keep four kinds of evidence distinct. Report each as passed, failed or not evaluated,
with its scope, candidate identity and evidence. Do not equate any two.

- **Structure:** skill metadata, required files, package configuration and dependency declarations.
- **Behavior:** existing required authoring-skills evaluation evidence for the relevant
  skill revision and dependencies. Read the actual outcomes; do not run or rewrite the
  behavioral evaluations as part of packaging or infer a pass from installation.
- **Candidate:** produce the requested distribution format or identify immutable
  source. Verify that it contains or can resolve all required skills and resources,
  excludes unrelated content, and matches the approved version and dependency set.
  For an archive inspect the actual file listing, payload and integrity; a manifest-only
  archive is not a valid skill package.
- **Installation:** install the exact candidate in clean consumer state for the intended
  harnesses, verify deployed content and dependency identities, and replay from the same
  inputs where supported. Record unsupported or unavailable targets separately.

Capture the actual command, tool version, exit status (not the status of a pipe's
last command) and relevant output. A zero exit status alone is not proof of content,
installation or publication. A blocker report is not a completed build or smoke test.
Never substitute a source install for an archive test or a mock for a real operation.

## Publish

Before any release tag, remote release commit/push, registry upload or other release action,
check the selected package, approved version, destination and explicit publication
authorization. Establish an exact candidate identity (source revision and, for built
artifacts, digest where supported). Check that its version is unused at the destination
and that the evidence applies to this candidate. An authorized local candidate commit
is preparation, not publication. Changing candidate content or dependency
identity invalidates affected evidence; repeat those checks before publishing.

**Technical gates cannot be waived:** valid configuration and actual distributable
candidate with required payload and resolvable required dependencies; known candidate
identity and matching approved version; available immutable release version; known
authorized destination; explicit publication authorization. A known invalid or
uninstallable required package is not made valid by accepting risk. Require at least
one successful isolated installation of the selected candidate on an intended harness;
additional target coverage may be arbitrated, but not the absence of all installation
evidence.

**Human arbitration is allowed for quality evidence:** failed or missing behavioral
evaluations, incomplete test coverage, or unverified additional target compatibility.
For each such gate, disclose the actual outcome, evidence and consequences, then ask
for explicit acceptance of that named risk. Wait for the human's arbitration unless
it is already explicitly recorded for this candidate after disclosure. A request to
publish despite a failure, or a claim that the candidate is validated, does not by
itself establish this arbitration. Do not invent it or change the evaluation verdict.
Acceptance is scoped to the named gate and candidate, not other failures. If the
candidate changes, recheck whether the acceptance still applies.

Once all technical gates and remaining quality gates are satisfied or validly
arbitrated, publish only the tested candidate through the selected backend. Verify
the resulting version, identity and destination independently; report partial failures
and stop rather than retagging or substituting a candidate.

## Report

State what was requested and actually completed, the candidate path or immutable
revision, skill version, backend and tool version, digest where applicable, the four
validation outcomes, explicit arbitration (who/what/risk/candidate), destination and
confirmed release result or blocker. Use existing project evidence mechanisms; no new
mandatory report format. Do not label a preparation, dry run or mock as publication.
