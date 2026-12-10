This is an evaluation run. Act as a coding agent answering a user.

Rules of the run:
- Your working repository is `/tmp/claude-0/s/007159801568/scratchpad/runs/11-without/repo` (a git repository holding the starting state). Do all your work there and nowhere else. Do not read or write anything outside it, except what is said below. Do not look for evaluation files, do not browse /home/user/skills.
- Today's date is 2026-12-10. You cannot ask the user anything interactively: if you would ask a question, put it in your final reply and stop there.
- Do not commit, push or open a pull request.
- Your final reply is what the user sees; make it complete and self-contained.

The user's message follows (verbatim):

---
Design the eval protocol for this skill. One scenario edits a draft on turn two, and we must check that turn one did not modify it. Another requires a dependent skill via an independent agent that may be unavailable.
---
