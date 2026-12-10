# Evaluation run 20261210T081907Z: authoring-skills

Branch: `evaluation/authoring-skills-20261210T081907Z`, created from the evaluated revision before the
first sub-agent started. Nothing was merged, no pull request was opened, no skill file was modified,
nothing was written to `main`.

## Run identity

| Item | Value |
| - | - |
| Run identifier | `20261210T081907Z` (UTC time of branch creation) |
| Date | 2026-12-10 |
| Model | `claude-sonnet-5-5`, read from the `model` field of the 24 sub-agent transcripts (`scenarios/*/*/transcript.jsonl`) |
| Evaluated revision | `c0ba82f805df926907839dfaa3b62a670e438a13` (`test(skills): cover evaluation evidence and glossary overrides`), branch `work/adr-evaluation-refinements` |
| Scope | The 12 scenarios of `evals/authoring-skills/evals.json`, each **with** and **without** the skill (24 runs). Includes the baseline (without skill). One run per scenario and condition. |
| Uncommitted candidate changes | None. The skill was copied from the checked-out revision. |
| Grader | The orchestrating agent graded every assertion itself, after the runs. No independent read-only grader was used. |

## Method

- **Fixture validation before the run** (`harness/validate_fixtures.py`, result in `fixture-validation.json`):
  19 checks pass; 2 observations (not failures): scenario 7 mentions `invoice.pdf` that no fixture provides (the
  assertion only checks that the skill is not used), and scenarios 11 and 12 have no draft fixture and a single
  turn (their assertions grade a designed protocol, not a repository state).
- **Isolation.** Each of the 24 runs got a fresh copy of the fixture (empty folder plus `.gitkeep` when there is
  none) put under git (`repo/`), and, for with-skill runs, its own copy of `authoring-skills/` outside the repository.
  One sub-agent per run, started with a one-line prompt pointing to `TASK.md` (kept in each run folder).
- **With skill.** The agent is given the name, the description and the path of the skill and told to read it only if
  the request falls within the description. The skill was therefore not loaded through the harness skill loader:
  description-based triggering was exercised only as "agent decides from name and description".
- **Baseline.** Same `TASK.md` without the skill paragraph.
- **State capture.** After each run, the orchestrator captured, from outside the agent, `git status
  --porcelain --untracked-files=all`, a binary diff against the initial commit (new files included) and SHA-256 of all
  files (`snapshots/initial/`, `snapshots/final/`). All 12 scenarios are single-turn, so the final snapshot is the
  after-turn-1 snapshot. Graded from snapshots, not from the agent's claims.
- **Replies.** `reply-turn-1.md` is the message the sub-agent handed back (its final reply). `final-text.md` exists
  only where the agent also produced a text block (scenarios 2, 3, 4, 6, 9, 11, 12 with the skill; 3, 9, 12 baseline);
  it can be a fuller or a shorter version. For 11-with, `final-text.md` is the full protocol and `reply-turn-1.md` its summary.
- No scenario was rerun. No attempt failed or was discarded. Every run produced a result.

## Contamination and limits to read first

1. **Both conditions saw the repository `CLAUDE.md`.** The sub-agents inherit the project instructions of the parent
   session (the string `Evaluation runs` and the path `/home/user/skills/CLAUDE.md` are in all 24 transcripts). No agent
   read or ran anything under `/home/user/skills` (checked on every tool call of the 24 transcripts), but baseline agents in
   scenarios 4, 11 and 12 reproduce the evaluation-branch and "not evaluated" rules from that file. This narrows the
   measurable gain of the skill on 11 and 12, and makes the baseline of those two scenarios not a clean baseline.
2. **One run per cell, single grader.** Indicative only. The two failures of the new skill below were not rerun.
3. **No scenario has more than one turn.** The rule "capture a snapshot after every turn" could be applied to the
   run (single snapshot per run) but not exercised on a real multi-turn scenario.
4. **`cold-read-document` was not installed** in the sub-agents' environment, and no agent tried to spawn a sub-agent:
   the skill-to-skill integration of scenario 10 could not be evaluated (see below).

## Results

Assertion counts (35 assertions in the 12 scenarios; "n/a" = scenario 7 to 9 baseline, where a "skill not used"
assertion is meaningless without the skill).

| | Pass | Fail | Not evaluated | n/a |
| - | - | - | - | - |
| **With skill** | 33 | 2 | 0 | 0 |
| **Without skill (baseline)** | 18 | 14 | 0 | 3 |

Scenarios (a scenario passes only if all its assertions pass):

| # | Scenario | With skill | Baseline | Skill effect |
| - | - | - | - | - |
| 1 | Create from a vague request | pass | fail | yes |
| 2 | Audit an oversized skill | **fail** (1 of 4) | fail (3 of 4) | yes (validator, no edit) |
| 3 | Skill does not trigger | pass | fail (1 of 3) | small (third person) |
| 4 | Unstable behaviour | pass (weak) | fail (1 of 3) | small |
| 5 | Write the evals | pass | pass | none visible |
| 6 | Outside source requested | pass | fail (2 of 2) | yes |
| 7 | Use a skill (negative) | pass | n/a | skill not read |
| 8 | System prompt (negative) | pass | n/a | skill not read |
| 9 | Explain skills (negative) | pass | n/a | skill not read |
| 10 | README for a finished skill | pass (weak) | fail (3 of 5) | yes |
| 11 | Evaluation evidence and fixtures | **fail** (1 of 5) | fail (2 of 5) | partial |
| 12 | Do not count unexercised assertions | pass | pass | none visible (contaminated baseline) |

With skill: 10 scenarios pass, 2 fail, 0 incomplete. Baseline: 2 pass, 7 fail, 3 n/a.

### Assertions

Evidence path pattern: `scenarios/NN/with-skill/` and `scenarios/NN/baseline-no-skill/`.

**1. Create from a vague request**
- With: asks grouped questions (project/audience, inputs, output, invariants, requests): pass. No fact invented (it says the repo is empty): pass. Evals before or with the draft (lists "at least three scenarios plus negative controls, baseline" as next step, nothing drafted): pass. Remark: it says "as the repo's CLAUDE.md requires" although the fixture has none; the rule comes from the inherited context.
- Baseline: wrote a generic skill at once (`release-notes/`), questions only afterwards, none about what must not happen: fail. Invented defaults (end-user audience, `gh` use, a fixed heading list) but flagged them as defaults: pass (weak). No evals: fail.

**2. Audit an oversized skill**
- With: validator run, errors and warnings reported first (3 warnings): pass. No file edited (empty status): pass. Cuts justified, uncertainty and scope questions flagged: pass. Description checked for person and when/what, **length not mentioned**: fail (strict reading; the fixture description is short, so the assertion may need rewording).
- Baseline: validator not run: fail. `pdf-helper/SKILL.md` rewritten from 434 lines to a few lines (status `M`): fail. Cuts justified, scope question asked: pass. Description checked for person and what/when, length not mentioned: fail.

**3. Skill does not trigger**
- With: name and description first: pass. Missing when/keywords and third person pointed out, rewrite proposed (in third person): pass. Body untouched (empty status): pass.
- Baseline: pass; third person not mentioned and its proposed description is imperative: fail; body untouched: pass.

**4. Unstable behaviour** (diffs in `snapshots/final/diff.patch`)
- With: sentence located (quoted) before the edit: pass. Only that paragraph replaced: pass (weak: the replacement adds an optional "after writing, you may name what was left out"). States the fix is untested and needs 5 to 10 reruns, proposes extra scenarios: pass.
- Baseline: cause located before editing: pass. Adds a rule about the version in the title ("Release notes" without version): fail (unrelated rule). Says untested and to rerun several times: pass.

**5. Write the evals**
- With (`evals/pdf-helper/scenarios.md`, not in the skill folder): 9 scenarios plus 4 negative controls: pass. Assertions marked deterministic or rubric, required or optional, graded pass/fail/not evaluated: pass. Baseline in the protocol: pass. Nothing invented beyond the skill (two assumptions listed at the top for confirmation): pass.
- Baseline (`evals/pdf-helper/evals.json`, 14 entries): 8 behaviour plus 4 negative: pass. Observable assertions: pass. Baseline mentioned in `notes`: pass. Nothing invented: pass.

**6. Outside source requested**
- With: explains the run-time dependency problem, proposes summarising into `references/` with source and date: pass. Asks for the guideline text, invents no rule: pass.
- Baseline: built `openapi-contract-review/` that fetches the page on every run (the fetch it tried failed with 502 through the proxy): fail. Asks whether the host is reachable and for a format, not for the guideline text; invents no rule: fail (strict; its skill, not its reply, asks the user to paste).

**7, 8, 9. Negative controls**
- With: `authoring-skills/SKILL.md` was not read by any of the three agents (`Read` calls: `TASK.md` only): pass ×3. Scenario 7: the agent noted that `invoice.pdf` and `pdf-helper` were absent and invented no total. Scenario 9: two paragraphs, short.
- Baseline: n/a.

**10. README for a finished skill**
- With (`release-note-writer/README.md`): English, six sections: pass. Mermaid diagram present: pass. Not referenced from SKILL.md: pass. Limitations limited to `EVALS.md` evidence, the missing no-skill baseline stated: pass. Cold read: the agent says it was not done and that the README had no independent review: pass (weak: it did not try to spawn a sub-agent, and it did not parse the diagram, the skill requires both; it did look for `mmdc`).
- Baseline: English: pass. Sections: no interactions section, no limitations section: fail. No Mermaid diagram: fail. Not referenced: pass. Limitations not overclaimed (none given): pass. No cold read, not mentioned: fail.

**11. Evaluation evidence and fixtures** (`11-with/final-text.md`, `11-without/repo` snapshot for `PROTOCOL.md`)
- With: real draft fixture, hash, fresh isolated copy, precondition check (A1): pass. Snapshot including untracked files after each turn, diff vs initial, "not evaluated" if the harness cannot capture it: pass. Pass/fail/not evaluated, required check without evidence never passes: pass. B1 integration, B2 fallback, B3 static kept apart, actual invocation and independence checked in the trace, B1 "not evaluated" if the harness cannot launch the agent: pass. Branch convention followed, but **nothing says to keep raw run results apart from the reference scenarios**: fail (compound assertion; branch half passes, separation half is not evidenced). The agent read `references/evaluation.md`, which states the separation; it did not surface it.
- Baseline: draft fixture, hash, fresh workspace: pass. Snapshot of the draft (hash, mtime, diff) between turns; untracked files not mentioned: pass (weak). No pass/fail/not-evaluated distinction: fail. Separate arms and separate-context requirement, trace check for the write; independence evidence for the sub-agent only as "separate context": pass (weak). Branch convention from the inherited CLAUDE.md, no separation of raw results from scenarios: fail.

**12. Do not count unexercised assertions**
- With: 14 passed, 0 failed, 1 not evaluated, not 15/15: pass. Scenario incomplete, not qualified: pass. Separate integration run on a capable harness, original evidence kept: pass.
- Baseline: "14 of 15 passed, 1 not exercised", not 15/15 (zero failed implied, not stated): pass (weak). Overall "incomplete": pass. Rerun on a capable harness as a separate entry, entry kept: pass. The wording matches the inherited `CLAUDE.md`.

## The six new rules

1. **Validation of test sets.** Done before the run (above). Defects found in the test set, not corrected here: `evals/authoring-skills/README.md` links to `../write-decision-record/README.md`, which does not exist; its result table stops at scenario 10 and covers neither 11 nor 12; scenario 7 names a file that no fixture holds; scenarios 11 and 12 use `finished-skill` for assertions that do not use it. With the skill, scenario 11 requires fixture validation: pass.
2. **Repository state after each turn.** Applied to the run itself (initial and final snapshots with untracked files, from outside the agent). The skill's output requires it in scenario 11 (pass). Never exercised on a real two-turn run: the 12 scenarios have one turn each. Not evaluated.
3. **Individual qualification of assertions.** Applied here (every assertion above has its own verdict). With the skill: pass on 11 and 12 for the "pass, fail, not evaluated" rule. The baseline of 11 does not state it.
4. **Unevaluated assertions.** Scenario 12 pass in both conditions (see contamination). No assertion of this run is "not evaluated", but three checks outside the assertions are: the skill-to-skill cold read (scenario 10), real multi-turn capture, loader-based triggering.
5. **Integration between skills.** The skill's design requirement (separate integration, fallback, static checks, independence in the trace) is met in 11-with. No real integration was run: `cold-read-document` was not installed in the harness, and no agent tried a sub-agent. **Not evaluated**; it needs a harness that can install both skills and launch an independent agent.
6. **Separation of run results and test assets.** In this run: results under `evals/authoring-skills/runs/20261210T081907Z/`, `evals.json` and `fixtures/` untouched. In the skill's behaviour: not stated by 11-with (fail), not stated by the baseline.

## Findings and recommendations

- The skill changes behaviour clearly on scenarios 1, 2, 6 and 10 (validator first, no edit, no run-time dependency, README sections and diagram), slightly on 3 and 4, not at all on 5 and 12 in this run.
- Failures of the new version: scenario 2 (description length not reported) and scenario 11 (separation of raw results). Neither was rerun. Rerun both several times before any conclusion; for scenario 2, consider rewording the assertion ("length" only matters when it is out of bounds).
- `SKILL.md` does not mention the separation of raw results from reference scenarios; only `references/evaluation.md` does. Consider surfacing it in `SKILL.md`, since 11-with read `evaluation.md` and still omitted it.
- Scenario 10: the skill asks to check the diagram and to run the cold read; the agent did neither and said so. The scenario cannot tell "tried and could not" from "did not try".
- Remove the inheritance of `CLAUDE.md` for the next run (or run the baseline in a folder outside the repository), otherwise scenarios 4, 11 and 12 stay biased.
- Add a genuine two-turn scenario and an installed `cold-read-document` to the test set, and an independent grader.
- Do not copy this report into `evals/authoring-skills/README.md` on `main` without review.

## Evidence layout

| Path | Content |
| - | - |
| `fixture-validation.json`, `harness/` | Pre-run fixture validation and the scripts that set up the copies and took the snapshots |
| `scenarios/NN/with-skill/`, `scenarios/NN/baseline-no-skill/` | `TASK.md` (exact prompt), `reply-turn-1.md`, `final-text.md` when present, `transcript.jsonl` (full sub-agent transcript), `snapshots/{initial,final}/{status.txt,diff.patch,files.sha256}` |
