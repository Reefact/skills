I wrote the README for release-note-writer at `/tmp/claude-0/s/007159801568/scratchpad/runs/10-with/repo/release-note-writer/README.md`. Nothing is committed, and `SKILL.md` does not reference the README.

It is in English and has the six sections the authoring-skills skill requires:
- **Purpose**
- **Features**, with a Mermaid flowchart of the decision path: no change given means ask, otherwise write the file
- **Prerequisites**
- **Examples of use**
- **Interactions with other skills**: none
- **Known limitations**, using only the evidence in the existing `EVALS.md`

**Limitations stated in the README**
- Each scenario ran once on the default model on 2026-11-26. The 4 reruns cover only the earlier refusal case, where 4 of 4 wrote the file.
- The recorded results include no run without the skill, so they don't show how much the skill changes the behaviour.
- Only the default model was tested.
- Nothing specifies or tests the version heading format, or what happens to categories with no changes.

**Checks not done**
- **Mermaid diagram:** I did not check that it parses, because I did not look for or run a Mermaid parser. It is simple flowchart syntax.
- **Cold read:** I did not run it. The skill asks for a fresh sub-agent that gets only the README plus the `cold-read-document` skill, and I could not start one here. The README has had no independent review.
- **Repository checks:** the repo has no `CLAUDE.md`, and I did not run the validator.

**Open issues**
- `EVALS.md` sits inside the skill folder, so installing the skill would copy it. The authoring-skills rules say evals live outside the skill folder. I left it alone because you only asked for the README. Do you want it moved?
- The eval summary has no explicit baseline run and no eval date beyond 2026-11-26. If a without-skill baseline exists, add it to the limitations.

Suggested next step: run the cold read on the README, then commit it.