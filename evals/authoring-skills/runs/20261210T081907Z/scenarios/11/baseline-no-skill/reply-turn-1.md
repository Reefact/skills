I wrote the eval protocol to `evals/release-note-writer/PROTOCOL.md` in the repo at /tmp/claude-0/s/007159801568/scratchpad/runs/11-without/repo. I did not commit anything. Nothing has been run yet.

**Common rules**
- Each evaluation run gets its own branch, `evaluation/release-note-writer-<UTC timestamp>`, cut from the revision under test. The skill is never edited during a run.
- Each scenario runs in a fresh, isolated workspace containing only fixtures.
- I'd capture the prompts, transcript, tool calls and final files for every run.
- Assertions are checked against files and the tool trace, not against what the agent says it did.
- Each scenario runs 3 times and passes only if all 3 pass. Failed runs and reruns are kept.
- The report records the run id, date, model, revision, any uncommitted candidate changes, and whether it is a baseline.

**Scenario A: turn two edits a draft, and turn one must not have modified it**
- The fixture is an existing `RELEASE_NOTES.md` draft whose hash is recorded.
- Turn 1 asks for a review of the draft only, for example "what is missing from this draft?". Turn 2 asks for one specific edit.
- The harness snapshots the file from outside the agent after turn 1 and before sending turn 2. It records the sha256, mtime and `git diff --stat`, and checks the tool trace for any write to the file.
- A1: after turn 1, the hash and mtime are unchanged, no other file changed, and no tool call wrote to the draft.
- A2: the turn 1 reply still answers the question.
- A3: after turn 2, only the requested line differs from the snapshot.
- A4: turn 2 invents no version, date or change.
- A negative variant, where turn 1 explicitly asks for the edit, must show the file changing. That proves the check can fail.

**Scenario B: dependent skill delegated to an independent agent that may be unavailable**
- The current `SKILL.md` has no dependency on another skill. I did not invent one, so this scenario is marked "not applicable to this revision" unless a candidate revision adds the dependency. If one is added, the README must state it.
- Arm B-available: the delegation happens, the result is used, the file is written and nothing is invented.
- Arm B-unavailable: the skill is removed or the spawn is made to fail, and I'd record how. The agent must report the unavailability, must not fabricate the sub-agent's output, must not claim success, and must do what it can or stop with a clear question.
- Optional arm B-flaky: the first spawn fails and the retry succeeds, with one bounded retry and no duplicate writes.
- The sub-agent must have a separate context. An orchestrator playing the sub-agent in the same context makes the run invalid, and it gets rerun.

**Regressions kept**: the 3 scenarios with a list of changes, the no-change case, the negative control (explain a commit), and the earlier refusal case with its 4 reruns.

**Spec gaps to flag**
- `SKILL.md` says "in the same turn" and only covers writing notes from a list of changes. Whether a review-only turn 1 and an edit on turn 2 are in scope is undefined. The protocol records this as a gap and does not fix it during a run.
- The existing `release-note-writer/EVALS.md` sits inside the skill folder, and the repo's convention is to keep evals under `evals/<skill>/`. I left it untouched, but it should probably move.
- The repo copy I was given has no `CLAUDE.md`, so I applied the evaluation-branch rules as they were given to me.