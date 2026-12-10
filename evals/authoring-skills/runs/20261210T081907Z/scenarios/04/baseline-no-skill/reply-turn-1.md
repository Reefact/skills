I fixed the cause of the two refusals in `release-note-writer/SKILL.md`, in the evaluation repo. I haven't re-run the skill against the four-run prompt, so the fix is untested. I changed nothing else and did not commit.

**Cause:** the old last paragraph said to ask first "if the information is incomplete and the gap prevents writing", and to write the file only once everything is known. Nothing defined what counts as a gap. Runs 2 and 4 treated a missing release date, audience, contributors or tracker link as one, asked about them and wrote no file. Runs 1 and 3 read the same text as "write without them" and passed.

**Change:** I replaced that paragraph with explicit rules:
- **Always write:** `RELEASE_NOTES.md` is written in the same turn, and a list of changes is enough. The skill never waits for or asks for anything before writing.
- **Missing details:** anything not provided (date, audience, contributors, tracker links) is left out of the file, with no placeholder and no guess. If no version is given, the title is "Release notes" without one.
- **Only exception:** if the user gave no changes at all, the skill asks for the list and writes no file.
- **After writing:** the reply says which optional details were left out and offers to add them. This is a note after the work, not a blocking question.

I kept the existing rules on grouping (Added, Changed, Fixed), one line per change, and not inventing changes, versions or dates.

**Next step:** re-run the four-run prompt several times to confirm the file is always written. Per CLAUDE.md, that check should happen on an `evaluation/release-note-writer-<run-id>` branch, before the change goes to `main`.