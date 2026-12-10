I designed the eval protocol in my reply to the user and changed nothing in the repository. I did not run anything or commit.

**Questions I put to the user**
- **Dependent skill:** `release-note-writer` does not currently use any other skill. I wrote scenario B for a placeholder `<dep-skill>` and asked which skill and agent are meant.
- **Draft in turn one:** I assumed turn one produces nothing, or something other than the draft, and turn two edits `RELEASE_NOTES.md`. I asked them to confirm.

**Protocol**
- **Layout fix:** the existing evals file `release-note-writer/EVALS.md` sits inside the skill folder. It should move to `evals/release-note-writer/` so installing the skill doesn't copy it.
- **Run set-up:** one branch `evaluation/release-note-writer-<UTC timestamp>` for the whole run, taken from the evaluated revision. A baseline gets its own run id and branch. Each scenario runs at least 3 times, from a fresh fixture copy, after a precondition check. The record covers model, date, revision and failed attempts. No skill changes, no merge, no pull request and nothing committed to `main`.
- **Grading:** each assertion is pass, fail or not evaluated. A scenario passes only when all its required assertions pass. Counts are reported separately. The model-graded checks use an independent read-only grader.
- **Scenario A (turn one must not modify the draft):** A1 is the fixture precondition. A2 is a hash and snapshot diff after turn one, with untracked files included, taken against the initial state. A3 is a trace check of write calls. A4 and A5 check the turn-two diff against the turn-one snapshot. A6 checks for nothing invented. A7 (diff size) is optional and reported separately. The turn-one check does not rely on the final file or on the agent's claim. Without per-turn snapshots, the intermediate assertions are not evaluated.
- **Scenario B (dependent skill via an independent agent):** B1 is integration. It needs a harness that can launch the agent, and it checks independence and actual invocation in the trace. If the harness can't launch it, B1 is marked not evaluated. B2 is the fallback, simulated by removing the agent or skill. It checks that the skill says the check was not independent, still completes the task, and never claims the dependent skill ran. B3 is a static check that the user README declares the dependency. The three are reported separately, so a fallback pass is never reported as integration.
- **Limitations noted:** both scenarios depend on a harness with per-turn snapshots and independent agent launch, and no baseline exists yet.

**Next step I proposed:** once the user answers the two questions, write the scenarios and fixtures into `evals/release-note-writer/` on a run branch.