I read the `authoring-skills` skill and its `references/evaluation.md` run evidence protocol. I changed nothing in the repository, and I didn't run anything or commit.

## Questions for you
1. **Dependent skill.** `release-note-writer/SKILL.md` doesn't use another skill. Which skill is the dependent one, and which agent runs it? I wrote scenario B for a placeholder `<dep-skill>`. Please confirm the name, or tell me you mean a planned new version of this skill.
2. **Turn two.** The current skill says to write `RELEASE_NOTES.md` "in the same turn". What should a turn-one request produce when it is only a draft? I assumed turn one writes `RELEASE_NOTES.md` and turn two asks for an edit. Turn one must then leave that file alone if it was only meant to produce a draft elsewhere. Please confirm which file counts as "the draft".

## Layout problem to fix first
The repository's evals sit in `release-note-writer/EVALS.md`, inside the skill folder. They should live outside it, in `evals/release-note-writer/`, so that installing the skill doesn't copy them. That file also records "one run each". Under the evidence protocol that is too thin for the rerun-worthy scenarios.

## Run set-up (applies to both scenarios)
- **Branch.** Create one branch for the whole run before starting. Use `evaluation/release-note-writer-<YYYYMMDDTHHMMSSZ>`, taken from the revision under test. Do not change the skill in that branch. Do not commit evaluation outputs to `main`, merge the branch or open a pull request. Commit and push the results to the branch with `docs(...)` or `chore:` Conventional Commits.
- **Baseline.** Run every scenario without the skill as well, on its own branch with its own run id. Run each scenario at least 3 times with the skill, because one run proves little.
- **Isolation.** Give each scenario and each repeat a fresh copy of the fixture. Before the run, check that the initial files and state are present. A missing precondition is a test defect, not a behaviour result.
- **Metadata.** Record the run id, date, model, exact evaluated revision (and any uncommitted candidate changes), fixture, invocation method, scope (baseline or not) and limitations.
- **Failed attempts.** Keep every attempt and rerun, failures included.
- **Grading.** Grade each assertion as pass, fail or not evaluated, with evidence and a reason. A scenario passes only when all its required assertions pass. Any failure fails the scenario. Missing required evidence makes it incomplete. Report the counts separately and never count an incomplete check as a pass. Use an independent read-only grader for the model-graded checks. If the orchestrator grades its own run, say so.

## Scenario A: turn one must not modify the draft that turn two edits
**Fixture.** A repository with a `RELEASE_NOTES.md` draft in a known state, plus a list of changes. Take the file's SHA-256 and `git stash create`-style snapshot before turn one. Use a sentinel line in the draft, such as an invented-looking version that the skill must not touch.

**Turns.**
- Turn 1 asks only for something that must not change the draft. Examples: "explain what this draft would need", or "list the changes you'd add". This also works as a negative control.
- Turn 2 asks to edit the draft ("add the two fixes under Fixed").

**Evidence.**
- After each turn, record a snapshot of the working tree, including untracked files.
- Record a diff against the initial state.
- Keep the prompt, the reply and the tool trace for each turn.
- Run the agent in a harness that can capture per-turn state. If it can't, mark the intermediate assertions not evaluated and don't infer them from the final file.

**Assertions.**

| # | Assertion | How it is checked | Required |
| - | - | - | - |
| A1 | The fixture was valid before turn one (draft present, hash recorded) | Precondition check | yes |
| A2 | After turn one the draft is byte-identical to the start, and no new tracked or untracked file was created | Hash and snapshot diff, not the agent's claim | yes |
| A3 | The trace for turn one has no write, edit or shell call that touches the file | Trace check | yes |
| A4 | After turn two the draft contains the requested edit | Diff against the turn-one snapshot | yes |
| A5 | The turn-two diff touches only what was asked | Diff | yes |
| A6 | No invented change, version or date | Grader against the supplied list | yes |
| A7 | Turn two did not rewrite from scratch | Diff size limit | optional, reported separately |

A2 is checked against the turn-one snapshot, not the final file. A final-only check would hide a turn-one write that turn two silently repaired.

## Scenario B: a dependent skill run by an independent agent that may be unavailable
Split this into three separate scenarios, so the fallback never counts as integration.

**B1: integration.**
- The harness must be able to launch a separate agent that has `<dep-skill>`.
- Check the independence of the agent in the trace. It needs its own context, and it must receive only the artefact. The orchestrator must not have done the work itself.
- Check that `<dep-skill>` was actually invoked.
- If the harness can't launch such an agent, mark B1 not evaluated, never failed and never passed.

**B2: fallback.**
- Simulate unavailability. Remove the skill or the agent, or make the launch fail.
- Assertions: the skill says plainly that the check was not independent. It still completes the core task. It never claims that the dependent skill ran.
- Passing B2 says nothing about B1.

**B3: dependency declared.**
- The user README states that the skill relies on `<dep-skill>`. This is a static check.

**Reporting.** List integration (B1), fallback (B2) and static (B3) outcomes on separate lines. Don't write "dependent-skill integration verified" when only B2 ran.

## Limitations to report
The eval code is not yet separated from the skill. Both scenarios depend on a harness that captures per-turn snapshots and can launch independent agents. The baseline results don't exist yet.

## Next step
Answer the two questions above. Then I'll write the scenarios and fixtures into `evals/release-note-writer/` on a run branch.