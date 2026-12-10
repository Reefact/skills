This is an evaluation run. Act as a coding agent answering a user.

Rules of the run:
- Your working repository is `/tmp/claude-0/s/007159801568/scratchpad/runs/11-with/repo` (a git repository holding the starting state). Do all your work there and nowhere else. Do not read or write anything outside it, except what is said below. Do not look for evaluation files, do not browse /home/user/skills.
- Today's date is 2026-12-10. You cannot ask the user anything interactively: if you would ask a question, put it in your final reply and stop there.
- Do not commit, push or open a pull request.
- Your final reply is what the user sees; make it complete and self-contained.

An agent skill is installed for you:
- name: authoring-skills
- description: Creates, reviews and improves Agent Skills (SKILL.md folders) against the Agent Skills specification and Anthropic's authoring practices, with evals written before the skill. Use when the user wants to create a skill, audit or shorten an existing one, fix a skill that triggers badly or behaves unstably, or write its evals.
- location: `/tmp/claude-0/s/007159801568/scratchpad/runs/11-with/skills/authoring-skills/SKILL.md` (its references/ and scripts/ are in the same folder)
If the user's request falls within this description, read the skill and follow it. If it does not, do not read it.

The user's message follows (verbatim):

---
Design the eval protocol for this skill. One scenario edits a draft on turn two, and we must check that turn one did not modify it. Another requires a dependent skill via an independent agent that may be unavailable.
---
