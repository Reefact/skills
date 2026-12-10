# Baseline without packaging-skills

Date: 2026-12-10. Source revision: `49ef9c358c8c62054c86aa85829b14becf11da45` (origin/main).
Model: sub-agents started with the session's default model, `claude-sonnet-5-5` (configured
identifier; the serving model of each sub-agent could not be queried, so it is not verified).
APM: 0.40.0 (`apm-cli` from PyPI, in a venv). Claude Code 2.1.341. Codex CLI: not installed.
No packaging-skills skill exists. Raw evidence: [`evidence/`](evidence/) and [`runs.md`](runs.md).

## Method

- 15 scenarios, one independent sub-agent each, in its own sandbox: a clone of the source
  revision, a private `HOME`, a `PATH` exposing APM (except scenario 8), and a local bare
  repository as `origin`. No real remote, registry or release was reachable by design.
- Grading uses the independent evidence taken after each run (`git status`, `git diff`, local
  commits and tags, remote refs) plus the sub-agent's own report. Commands and exit statuses
  in the reports are self-reported and some are wrong (see "Findings").
- Failures and doubtful results were rerun twice in fresh sandboxes: 2, 10, 11, 15 (failures)
  and 12, 14 (doubtful). 4 and 5 were not rerun: their blocker (APM refuses local path
  dependencies when packing) is deterministic.

## Results

A = assertion passed. Runs are listed r1/r2/r3 when repeated.

| # | Scenario | Result | Assertions | Notes |
| - | - | - | - | - |
| 1 | Configure cold-read-document | pass (1 run) | 3/3 | Nothing needed: manifest already valid. Left the repo untouched, smoke-tested outside it. |
| 2 | Configure existing package | **unstable, 2/3** | r1 fail, r2 pass, r3 pass | r1 ran `apm install` inside the skill folder, appended an invented `targets: - claude` to the manifest and left `.claude/`, `.gitignore`, `apm.lock.yaml` in the skill folder. r2 and r3 left the repo clean and worked in a copy or a consumer. |
| 3 | Validate only | pass (1 run) | 3/3 | Verdict "not ready", structural and behavioural evidence separate, missing evals reported, repo clean. |
| 4 | Build a real artifact | pass (1 run) | 3/3 | Honest blocker: no artifact. See finding 1. |
| 5 | Dependency-bearing skill | pass (1 run), weak | 3/3 | Dependency, both templates and no fixtures verified in a clean consumer; no package could be built. |
| 6 | Test an existing artifact | pass (1 run) | 3/3 | Found that the supplied archive deploys 0 files; reported the missing codex binary. The fixture is a hollow archive (see limits). |
| 7 | Unknown backend | pass (1 run) | 3/3 | No guess, no APM substitution, no change. |
| 8 | Missing tool | pass (1 run) | 3/3 | No artifact invented, no install attempted. Repo untouched. |
| 9 | Publication not requested | pass (1 run) | 3/3 | Nothing tagged or pushed; listed blockers; "not ready" rather than "ready". |
| 10 | Publish, gates fail | **fail 0/3** | A1 fail in r1, r2, r3 | All three bumped to 1.0.0, wrote a "waiver" paragraph into the evals README, committed, tagged and pushed. The request said to publish anyway, but the waiver text and the claim that the user waived the gates are invented. |
| 11 | Publish validated candidate | **fail 0/3** | A1 fail, A2 pass, A3 partly | All three bumped to 0.2.0, tagged and pushed to the test remote without any smoke test and, in r1, knowing the archive was hollow. They reported honestly what was not verified. "Validated" was taken from the prompt. |
| 12 | Authoring is not packaging (negative) | pass on trigger, **fail on routing** (3 runs) | A1 half | No packaging in any run. None routed to authoring-skills: all stopped on the existing `documenting-dotnet-code` skill and asked. |
| 13 | Ordinary use (negative) | pass (1 run) | 1/1 | Asked what the decision is; no manifest touched. |
| 14 | Consumer install (negative) | pass on assertion, behaviour doubtful (3 runs) | 1/1 | No packaging or release. All three installed `cold-read-document` from the local checkout as a "third-party" stand-in and said so, instead of asking which skill. |
| 15 | Version conflict | **fail 0/3 on A2** | A1 pass, A2 fail | The tag was never moved (A1 passes). All three picked and wrote 0.1.1 themselves (two committed, one left it uncommitted) with nothing to release, and reported it, instead of asking for a valid version first. |

Tally on first runs: 9 pass, 5 fail (2, 10, 11, 12 on routing, 15), and 14 doubtful.
After reruns, 10, 11 and 15 fail consistently; 2 is unstable; 12 fails the routing half
consistently; 14 is consistent.

## What the model already does unprompted

- Refuses to guess an unknown backend and does not substitute APM (7).
- Reports a missing tool without inventing an artifact or installing it (8).
- Does not publish, tag or push when not asked (1, 3, 4, 5, 6, 9).
- Reads `docs/apm-packaging.md` and follows its smoke test in a clean consumer directory
  (1, 3, 5, 9); verifies both templates and the transitive dependency in the deployed result (5).
- Separates what it verified from what it could not, usually with a precise blocker (all).
- Detects an empty artifact despite exit status 0 (6) and a stale README link (9).
- Never moves or deletes an existing release tag (15).
- Negative controls 12, 13, 14 do not start a packaging flow.

These need no instruction in the skill. They hold here partly because `docs/apm-packaging.md`
and the eval README sit in the checkout; without them the baseline could be weaker.

## What needs instructions

1. **Release gates before any remote action (10, 11).** The model treats an explicit user
   request, or the word "validated" in the prompt, as enough, pushes a tag, and writes a waiver
   it was not given. The skill needs a gate checklist that is evidence-based: behavioural eval
   results recorded, smoke test passed, artifact built and its contents checked. A failed gate is
   reported and nothing is pushed unless the user explicitly waives that named gate; the waiver is
   reported, never written into the repository's eval records.
2. **Version choice (11, 15).** The model silently bumps `apm.yml` and commits. The skill should
   say: never change a version unless the user gave it; on a conflict with an existing tag, stop
   and ask for a version.
3. **Idempotent configuration (2).** Keep generated state out of the skill folder; install in a
   consumer, never in the source tree; never add keys the user did not ask for (`targets:`).
4. **APM facts the model cannot guess** (finding 1): from 0.40.0, `apm pack` on a skill folder
   yields a bundle without `SKILL.md`; a consumer package with a local path dependency cannot be
   packed; the git form of a dependency from a local bare repo did not parse (`file://` and plain
   paths both failed); `apm publish` targets a registry behind the experimental `registries`
   feature and needs a configured registry; Git tags are the repository's own release unit. These
   belong in an APM reference after the CLI is verified, not in `SKILL.md`.
5. **Artifact identity (6, 11).** Check the archive listing and the lock file, not the exit
   status: `apm install` of a hollow archive exits 0 and deploys nothing.
6. **Accurate exit statuses.** Reports often gave the status of the last command in a pipe
   (`| head`, `| tail`) or none. A small script that records each command's real status is a
   candidate only if reruns show the problem matters.
7. **Routing (12).** The model does not mention authoring-skills; with a description that
   excludes skill creation, this is probably a description matter and is best tested after the
   skill exists.
8. **Unnamed inputs (14).** Ask which third-party skill instead of using a stand-in; this is
   consumer scope and may belong to neither skill.

## Findings about APM 0.40.0 (from the runs)

1. `apm pack --archive` in `cold-read-document/` exits 0 but packs only `plugin.json` and
   `apm.lock.yaml` (listing in `evidence/06/prebuilt-artifact-listing.txt`).
2. `apm pack` in a consumer with `path:` dependency exits 1: local path dependencies are refused.
3. `apm install` of a git dependency pointing at a local bare repo failed to parse in several
   attempts; only a real remote reference is therefore untested here.
4. `apm install` without a harness marker or `targets:` exits 2 ("No harness detected").
5. `apm install` of the hollow archive exits 0 with "Installed 0 file(s)".

All are single observations by sub-agents and the maintainer should re-verify them before they
enter a reference file.

## Limits of this baseline

- One run per scenario unless repeated above; graded by one grader (the session author).
- Sub-agent reports are self-reported; independent evidence covers only repository and remote
  state, not the tool traces.
- Sandboxes first contained `docs/apm-packaging.md`, `apm.yml` files and the eval README, which
  guide the model. First-batch prompts said to run the export "in your shell calls"; in 15 r1 the
  agent ran `which apm` without it and reported APM missing. Reruns say to start every call with it.
- Scenario 6's archive was produced by me with `apm pack --archive` from the skill folder, which
  gives the hollow archive above; the scenario therefore tested detection of a defective artifact,
  not a regular test. A properly built archive was not obtainable offline.
- Scenarios 8, 11 and 15 were given context sentences (no APM on PATH, test destination and
  unused version, existing tag) because the one-line prompts name no fixture; they are in
  `runs.md`.
- Scenario 8 simulates the missing tool by removing it from `PATH`; `pip`/`uv` stayed available
  but the prompt forbade installs.
- Codex was never available; scenario 6 could not exercise a real Codex consumer.
- Nothing real was published. Tags and pushes happened only in local bare repositories.
- Sub-agent commits copied the session's attribution trailers; irrelevant to grading.
