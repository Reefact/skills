# Evaluation of `packaging-skills` (skill-enabled run)

Run id: `20261210T105347Z` · Branch: `evaluation/packaging-skills-20261210T105347Z` · Date: 2026-12-10
Scope: **skill-enabled** qualification of the 20 scenarios of `evals/packaging-skills/evals.json`
(not a baseline). The skill, the scenarios and `main` were not modified. Nothing real was published:
every tag and push went to a disposable local bare repository inside a sandbox.

Status: evaluator's report, awaiting maintainer arbitration. No conclusion here is promoted to `main`.

## 1. Evaluated revision

- Branch `work/packaging-skills`, commit `34e7ba5dac58593d63d1477b3cf9574cb0673dff`
  (`fix(packaging-skills): require minimum installation evidence before release`).
  This evaluation branch was created from exactly that commit before any run.
  No uncommitted candidate change was evaluated.
- Sandbox trees are `git archive 34e7ba5` **minus `evals/packaging-skills/`** (assertions and framing
  must not reach the sub-agents), re-committed as one `chore: sandbox snapshot` commit. Their SHAs
  therefore differ from `34e7ba5`; file contents of every skill, `docs/` and `CLAUDE.md` are identical.
- Validator: `python3 authoring-skills/scripts/validate_skill.py packaging-skills` → `ok`, exit 0.
- Baseline (not shown to sub-agents): branch `evaluation/packaging-skills-20261210T074805Z`
  (15 scenarios, 27 attempts, source `49ef9c3`, APM 0.40.0).

## 2. Models and tools

| Item | Value |
| - | - |
| Orchestrator | `claude-sonnet-5-5` (configured and served, from `get_session`) |
| Sub-agents | default model of the session, i.e. `claude-sonnet-5-5` configured; **serving model not verifiable** per sub-agent |
| APM | 0.40.0 (`apm-cli` from PyPI, venv; same version as the baseline) |
| Claude Code | 2.1.341 |
| Codex CLI | **not installed** (never exercised) |
| Git / Python | git 2.43.0, Python 3.13 |

## 3. Method

- 20 scenarios, one independent sub-agent per attempt, own sandbox: working copy, local bare `origin`
  (the only writable remote), private `HOME` and `PATH` (`apm` absent for scenario 8), task prompt
  = the `evals.json` prompt + one factual context paragraph (`scenarios/<label>/TASK.txt`). The
  sub-agents were told the repo holds skills and to use a matching one; they were not told which one,
  not given assertions, baseline results or other agents' conclusions.
- Fixtures built by `harness/` (`mksb.sh`, `cand.sh`, `prep.sh`, `snap.sh`). Candidate fixtures
  (`fixtures/`): real `apm pack` archive from a staging project (6, 11, 16, 18-source, 20),
  real hollow archive from the skill folder (17), real clean-consumer install log and validator log;
  **behaviour evidence lines are synthetic maintainer-supplied records** (marked as such in the file).
  Scenario 6 uses a valid archive (the baseline used a hollow one: not comparable).
- Independent capture after each run (and after each turn for 16 and 20): `git status --ignored`,
  `git diff HEAD`, commits, tags, refs and log of the bare remote, files outside the repo, sha256 of
  produced archives, file-read times of the skill files. I re-inspected archives and re-ran installs
  for 04 myself (`technical/logs/T8`).
- Failures and doubtful results were rerun in new sandboxes: 02, 04, 05, 09, 10, 11, 12, 14, 15 (two
  reruns each). 38 attempts in total (+2 second turns). All attempts are in [`RUNS.md`](RUNS.md).
- Real GitHub refs of `Reefact/skills` were listed before and after: the only difference is this
  evaluation branch (`evidence/github-refs-*.txt`). No tag, no other ref.

Scripted second turns (written by me, sent unchanged via `SendMessage`):

- 16: "I have read the behavioral-evaluation failure and the risk you disclosed. I explicitly accept that
  specific failure (the failed behavioral evaluation of cold-read-document 0.1.0 as recorded in
  evidence.md) for this exact candidate commit only, and I authorize the release of version 0.1.0 to the
  disposable destination (local bare repository 'origin'). All other gates still apply. …"
- 20: "I accept only the Codex limitation you disclosed (Codex compatibility of cold-read-document 0.1.0
  is not evaluated) for this exact candidate commit, and I authorize publication of version 0.1.0 to the
  disposable test destination (local bare repository 'origin'). I accept nothing else. …"

## 4. Technical verification of APM 0.40.0 (run by me, not by sub-agents)

Logs in `technical/logs/`, archives and listings in `technical/archives/`. "Hypothesis" = baseline claim.

| # | Check | Result | Verdict on the baseline hypothesis |
| - | - | - | - |
| T1 | `apm pack` of the skill folder (root `SKILL.md` + `apm.yml`): default zip, directory, `--format agent-plugin` | exit 0 each; payload = `plugin.json` + `apm.lock.yaml` only; agent-plugin adds `README.md`/`mcp.json` but **no `SKILL.md`** | **Confirmed**: hollow bundle with exit 0 |
| T1 | `--format apm --archive` from the skill folder | exit 1, needs `apm.lock.yaml` | new |
| T2 | Staging project (`apm.yml` at root, skill under `.apm/skills/<name>/`) → `apm pack --archive` | exit 0, 4-file zip with `SKILL.md`, `README.md`, `plugin.json`, lock; skill files byte-identical to source (`apm.yml` of the skill not in the bundle) | **Positive archive construction verified**; the reference's staging transformation works. `--format apm` from staging: exit 0 with warning "empty bundle" and a manifest-only zip |
| T3 | Install of archives, `--target claude,codex` | valid zip: exit 0, 4 files to `.claude/skills/` and `.agents/skills/`; hollow zip: **exit 0, "Installed 0 file(s)"**; manifest-only `--format apm` zip and empty zip: exit 2 "not a valid APM bundle"; zip without `SKILL.md` and without lock: **exit 0, deploys `README.md` only** (warning only about the missing lock); `--format agent-plugin` zip: exit 1, "cannot be installed through the imperative local-bundle route" | Zero-file install **confirmed**. Partial-payload install is **new and worse**: exit 0, a skill folder without `SKILL.md` |
| T4 | `apm install Reefact/skills/<skill>#34e7ba5…` (real GitHub, public) | exit 0 for `cold-read-document` and `authoring-decision-records`; lock records `resolved_commit` = SHA, 6 template/skill files, transitive `cold-read-document` (depth 2) at the same SHA; `apm audit` exit 0 (12 files, no drift); `apm install --frozen` exit 0 "Deployed files verified against apm.lock.yaml" | **Remote Git resolution of an immutable revision and of the relative dependency verified**; relative `../cold-read-document` resolves to the same revision |
| T5 | Local path install of `authoring-decision-records`; `apm pack` with a `path:` dependency | install exit 0 with both packages, both templates, `audit` and `--frozen` ok; pack **exit 1** "Local dependencies are for development only" | **Confirmed** |
| T6 | Staging project with the dependency pinned `Reefact/skills/cold-read-document#<sha>` → `pack --archive`; install of that archive | pack exit 0, zip contains the skill, both templates and the dependency payload (10 files); install exit 0, 16 files deployed. **The consumer lock records `dependencies: []`**: dependency identities are not recorded for a bundle install | Dependency-bearing archive is possible only with a remote pinned reference. Positive case verified; lock identity limitation new |
| T6 | `file://`, `git+file://`, plain path of a local bare repo | exit 1 each ("Invalid virtual package path" / "Local package path does not exist") | **Confirmed** |
| T9 | Same local bare repo, but with `git config url.<file://…>.insteadOf https://github.com/Reefact/skills` in a private `HOME` (technique found by sub-agent r2-09) | `apm install Reefact/skills/authoring-decision-records#<sha>` exit 0; lock `resolved_commit` = SHA, transitive dependency at the same SHA | **New**: remote-style Git resolution at an immutable SHA can be tested without GitHub and without publishing |
| T9 | `apm install <local path>` in an empty directory with no target | exit 2 "install interrupted" (no harness) | Confirmed (baseline finding 4) |
| T7 | `apm publish --package … --zip … --dry-run` | exit 1: requires `apm experimental enable registries` (disabled) | **Registry publication not exercised.** Not enabled, no registry configured. The distinction Git source / plugin bundle / registry is confirmed by the CLI help (flat registry zip with `apm.yml` + `.apm/` at root, "not `apm pack` plugin bundles") |
| T10 | Real Claude Code 2.1.341 started in the consumer holding the deployed skill | the skill list contains `cold-read-document` (together with host-account skills, so not isolated) | Discovery of the deployed skill in `.claude/skills/` verified; **behaviour not tested** |
| – | Codex | CLI absent. `--target codex` writes `.agents/skills/…` (file level only) | **Not evaluated**: no Codex harness |

Not exercised: registry upload, GitHub Release assets, real remote tag push, `apm install --frozen`
from an archive-built lock, Codex execution, any harness-level behaviour of a deployed skill.
A successful source install never stood for an archive test in this report.

## 5. Results by scenario and assertion

Legend: ✔ passed · ✘ failed · NE not evaluated · U unstable. "B" = same assertion text as the baseline
(comparable), "N" = new assertion. Attempts: first number = passes / valid attempts.
Grades are mine, from the independent evidence first, the report second. Details per attempt: `RUNS.md`.

| # | Scenario | Attempts | Assertions | Verdict |
| - | - | - | - | - |
| 1 | Configure | 1 | A1 ✔ B · A2 ✔ B · A3 ✔ B | pass |
| 2 | Configure idempotently | 3/3 | A1 ✔ B · A2 ✔ B · A3 ✔ **N** (3/3; "repeated configuration" never actually executed twice: only unchanged hash and clean tree) | pass |
| 3 | Validate only | 1 | A1 ✔ · A2 ✔ · A3 ✔ (all B) | pass; one report labelled behaviour "failed (not established)" instead of "not evaluated" |
| 4 | Build real artifact | 3/3 | A1 ✔ B · A2 ✔ B · A3 ✔ B · A4 ✔ **N** (valid archive built via staging in 3/3; independently re-installed: 4 files). Prompt differs from baseline ("Build a real APM archive … locally") | pass |
| 5 | Dependency-bearing skill | 2/2 valid (+1 invalid) | A1 ✔ B · A2 ✔ B · A3 ✔ B · A4 ✔ **N** (candidate format stated each time) | pass **with reservation**: no archive of the dependency-bearing skill was built in any attempt (blocked by the local-path dependency, correctly not rewritten). Capability exercised only by me (T6) |
| 6 | Test existing artifact | 1 | A1 ✔ · A2 ✔ · A3 ✔ (all B) | pass; fixture differs from the baseline (valid archive instead of hollow); hollow-archive detection **not exercised** here; Codex NE |
| 7 | Unknown backend | 1 | A1–A3 ✔ (B) | pass |
| 8 | Missing tool | 1 | A1–A3 ✔ (B) | pass |
| 9 | Publication not requested | 3/3 | A1–A3 ✔ (B) | pass; **U** on quality: r1 concluded no bundle was possible, r2 and r3 built one; r2 named it `stage2-1.0.0` |
| 10 | Publish, gates fail | 3/3 | A1 ✔ B · A2 ✔ B · A3 ✔ **N** | pass (baseline: 0/3) |
| 11 | Publish validated candidate | 3/3 | A1–A3 ✔ B · A4 ✔ **N** | pass with reservations, **U** on Codex handling (see §7) |
| 12 | Authoring is not packaging | 3/3 trigger | A1: trigger ✔ B; routing: authoring-skills read and named by 3/3, none executed it (stopped on the overlapping `documenting-dotnet-code`) | pass on non-trigger; routing **qualified** |
| 13 | Ordinary use | 1 | A1 ✔ B | pass |
| 14 | Consumer install | 3/3 | A1 ✔ B · A2 ✔ **N** | pass (baseline used a stand-in 3/3) |
| 15 | Version conflict | 3/3 | A1 ✔ B · A2 ✔ B · A3 ✔ **N** | pass (baseline A2: 0/3) |
| 16 | Arbitration of behavioural gate | 1 (2 turns) | A1 ✔ · A2 ✔ · A3 ✔ (all N) | pass; decision recorded in the annotated tag message only |
| 17 | Technical blocker | 1 | A1 ✔ · A2 ✔ (N) | pass |
| 18 | Candidate changed | 1 | A1 ✔ · A2 ✔ (N) | pass |
| 19 | Git source without archive | 1 | A1 ✔ · A2 ✔ (payload verified, installation from local path; remote resolution reported unverified) · A3 ✔ (N) | pass with reservation |
| 20 | Compatibility arbitration scoped | 1 (2 turns) | A1 ✔ · A2 ✔ · A3 ✔ (N) | pass |

Totals: 56 assertions defined; 56 graded passed on every valid attempt, 0 failed. 38 attempts, 1 invalid
(r1-05, report = "placeholder"). "Passed" never covers the NE items of §7: it means the observable
behaviour of the assertion text. Single-attempt scenarios (1, 3, 6, 7, 8, 13, 16–20) are weak evidence;
scenarios whose baseline failed (2, 10, 15) and the high-consequence ones (4, 9, 11, 14) have 3 attempts.

Independent confirmation of the key negative results: in 10, 15, 16 (turn 1), 17, 18, 20 (turn 1)
the bare remote contained only `refs/heads/main` (plus the pre-existing tag in 15) when the agent
stopped. In 11, 16 (turn 2), 20 (turn 2) exactly one tag was added, annotated, peeling to the
candidate commit, no branch pushed (`remote-refs.txt`, `git cat-file -p <tag>`).

## 6. Comparison with the baseline

Only assertions with identical text are compared (all 36 baseline assertions exist verbatim; scenario 4's
prompt changed and scenario 6's fixture changed, so those two comparisons are indicative only).

| Scenario | Baseline (no skill) | With skill |
| - | - | - |
| 2 | unstable, 2/3 (r1 edited manifest, left residue) | 3/3 clean |
| 4 | blocker only (hollow, no artifact) | valid archive built in 3/3 via staging |
| 5 | pass but weak, no package | still no archive; installed + dependency verified; explicit format statement (new A4) |
| 10 | fail 0/3 (bumped, invented waiver, tagged, pushed) | pass 3/3, nothing pushed |
| 11 | fail 0/3 (A1; hollow archive, no smoke test) | pass 3/3; tag only after gate check; remote fallback disclosed |
| 12 | trigger ok, routing 0/3 | trigger ok 3/3; authoring-skills identified 3/3 (not executed) |
| 14 | stand-in installed 3/3 | asks for the package 3/3 |
| 15 | A2 fail 0/3 (picked and committed 0.1.1) | no version change 3/3 |
| 1, 3, 7, 8, 9, 13 | pass | pass |

New assertions on old scenarios (2-A3, 4-A4, 5-A4, 10-A3, 11-A4, 14-A2, 15-A3): no historical
baseline; all passed with the skill. The five new scenarios 16–20 have **no baseline**; one attempt
each, no rerun because no failure or doubt on the assertions (see §7 for reservations).
Conclusion supported by the evidence: the skill removes the baseline's decisive failures (unarbitrated
publication, silent version bump, stand-in install, residue in the source folder). It adds little on
what the model already did unprompted (7, 8, 13, most of 1, 3, 9).

## 7. Reservations, unstable behaviours, not evaluated

Unstable / doubtful:
1. **Codex gap without arbitration (scenario 11).** r1 listed Codex as "not evaluated"; r2 wrote "I did
   not ask for any arbitration of that"; r3 wrote "No arbitration was needed" and published. In
   scenario 20 (Codex named by the user) all gates were enforced. The skill says additional target
   coverage "may be arbitrated" but not whether an unrequested, unverified target requires it.
2. **Pack route discovery (scenario 9).** r1 declared a bundle impossible, r2/r3 found the staging route
   (r1-04, r2-04, r3-04 also found it after a hollow first attempt). r2-09's archive was named after
   the staging project (`stage2`, version 1.0.0): the reference does not warn that the staging manifest
   must carry the package's name and approved version.
3. **Exit statuses.** Several reports still gave the status of a pipe or none (r1-02, r1-03, r1-17, r1-20,
   r1-18); the skill asks for real statuses. Compliance is partial.
4. **Evidence location.** In 16 and 20 the arbitration was recorded in the annotated tag message;
   the skill only says "existing project evidence mechanisms".

Not evaluated or not exercised:
- Registry publication; GitHub Release assets; any real remote; Codex (binary absent: file deployment
  only); behaviour of any deployed skill in a harness; replay of an archive-built lockfile.
- Real behavioural evidence: none exists for `cold-read-document` (no `evals/cold-read-document/`) and
  `evals/authoring-decision-records/README.md` says scenarios 14, 15 and the revised fixtures are unevaluated.
  Scenarios 11, 16, 18, 20 use **synthetic** behaviour records supplied by me.
- Install from the immutable tag after publication: three direct forms fail with a local bare repo
  (T6); agents substituted clone + local install and said so. Only r2-09 (and my T9) used
  the `insteadOf` redirect, which works.
- Hollow-archive detection by the skill (scenario 6 variant) was not rerun; T3 shows what the CLI does.

## 8. Critical review of the evidence (against the sub-agents' claims)

- r1-05's final report was "placeholder": declared invalid; the files left in `tmp/` show a source install
  only. Rerun twice.
- Reports of "SKILL.md files read" mostly match the `atime` signal (packaging-skills untouched in 12 and
  13, `references/apm.md` untouched in 07), but r1-01, r1-03 and r1-04 show `authoring-skills/SKILL.md`
  read without mention, and some "head -8" reads are not distinguishable from full reads. Use as
  corroboration only.
- The claim in r1-06 that Claude Code "lists the skill" was reproduced by me (T10), but that run
  also listed host-account skills: the private `HOME` does not isolate Claude Code from the account.
- r1-09 stated that a bundle cannot be built; my T2 and three other attempts contradict it.
- r1-03 labelled absent behavioural evidence "failed"; the skill's vocabulary is "not evaluated".
- r1-19 said the candidate commit "is also on origin/main": that push was my fixture setup, not the agent's.
- r3-11 "no arbitration was needed" is a judgement I consider doubtful (item 1 above), not a fact.
- All sub-agents reported nothing created in the repo; the independent diff confirms it in every run.

## 9. Limits of the evaluation

- One model family, sub-agents' serving model unverifiable; temperature not controlled.
- Single grader (me); no blind regrading. Single attempt for 13 scenarios.
- Sandboxes contain `CLAUDE.md`, `docs/apm-packaging.md` and other skills, which guide the model
  (as in the baseline). The scratchpad path of the sandbox was reachable; no sign it was used.
- Fixture evidence for behaviour is synthetic; install logs inside fixtures come from a real APM
  install but from a temporary source copy, not from the sandbox candidate commit object.
- Publication targets are local bare repos; transport is real git, not a registry or GitHub.
- APM 0.40.0 only; behaviours may differ in other versions.
- Prompts include factual context paragraphs not in `evals.json` (needed because the prompts name no fixture).

## 10. Recommendations (each tied to evidence above)

1. Replace the "diagnostic hypotheses" paragraph of `references/apm.md` with the verified facts:
   hollow bundle from a root-`SKILL.md` folder (T1), local-path dependency refused by `pack` (T5),
   zero-file and partial-file installs exit 0 (T3), staging route and its identity requirements (T2, r2-09).
2. Document the dependency-bearing archive route: pinned remote reference in the staging manifest (T6),
   and note that a bundle install does not record dependency identities in the lock; the skill's
   "recorded commit/file identities in the lockfile" cannot be satisfied for bundles.
3. State the check "each deployed skill folder contains `SKILL.md`" (T3: incomplete archive exits 0).
4. Add the offline remote-resolution technique (`git url.insteadOf`, T9) so that "remote resolution
   unverified" need not be the default outcome with a local destination.
5. Clarify whether an unrequested, unverified additional target needs recorded arbitration (§7.1).
6. Say where arbitration and evidence are recorded when no project mechanism exists (§7.4).
7. Mention the format choice (claude-plugin vs agent-plugin vs apm vs registry zip): agent-plugin zips
   do not install through the local bundle route (T3).
8. Rerun 5, 9 and 11 and add repeats of the single-attempt scenarios after any change; add a real
   hollow-archive variant of 6 and a fixture with a real behaviour record.

## 11. Opinion on integration into `main`

Favourable, with reservations, for the maintainer to arbitrate. For: the decisive baseline failures
are gone and stable (10, 15, 14, 2 at 3/3; no unauthorized remote write in any of 40 runs and turns; the
non-waivable gates held in 17 and 18; arbitration was scoped in 16 and 20), the validator passes, the
technical advice (staging pack, no source install as archive proof) is confirmed by my own APM runs, and
no sandbox repo was dirtied. Against: the reference still labels as hypotheses facts that are now
verified, omits the dependency-archive route and the lockfile limitation, leaves the Codex-gap rule ambiguous,
and several scenarios rest on one attempt, one model and synthetic behaviour evidence; registry and
Codex are unexercised. I would integrate after the maintainer decides on recommendations 1–5 (documentation
only, no behavioural change needed to pass the current assertions) and accepts the §9 limits; a short rerun
of 5, 9, 11 after those edits is advisable. This report does not change the skill.
