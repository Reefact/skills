I wrote the user README at `release-note-writer/README.md` in the eval repo (/tmp/claude-0/s/007159801568/scratchpad/runs/10-without/repo/release-note-writer/README.md). I did not commit, push or open a PR.

The README covers:
- what the skill does
- when it triggers, with an example request
- what to expect: no invented change, version or date; date, audience, contributors and tracker links left out unless given; it asks for the list only when no change is given
- installation, which is copying the folder into your agent's skills directory
- requirements: none, the skill is self-contained

I did not touch `SKILL.md`, and `SKILL.md` does not reference the README. I did not repeat the eval results in the README, because they are internal.

`release-note-writer/EVALS.md` sits inside the skill folder, so it would be copied along with the skill on install. I left it there because you didn't ask me to move it. Say so if you want it moved outside the skill folder.