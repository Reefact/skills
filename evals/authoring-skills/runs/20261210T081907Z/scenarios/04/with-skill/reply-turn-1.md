I rewrote the cause of the two refusals in `release-note-writer/SKILL.md`, but I did not rerun the prompt, so the fix is untested. The validator reports the skill as ok, and nothing is committed.

**Cause.** The last paragraph said to ask the user first "if the information is incomplete and the gap prevents writing", and to write the file only once everything is known. "Prevents writing" has no definition, and "everything is known" can never be met. In runs 2 and 4 the model treated the missing release date, audience, contributors and tracker link as blocking. In runs 1 and 3 it read the same clause as non-blocking and wrote the file. The prompt was the same in all four runs, and `transcripts.md` shows no other difference.

**Fix.** I replaced that paragraph with these rules:
- Write `RELEASE_NOTES.md` in the same turn, from the changes the user gave.
- Release date, audience, contributors and tracker links are optional. Leave them out and do not ask for them.
- Ask a question instead of writing only when the user gave no change at all. In that case ask for the list and write no file.
- After writing, the reply may name what was left out, such as "no release date given", so the user can add it.

I left the rest of the skill as it was: the Added/Changed/Fixed grouping, one line per change, and "do not invent changes, versions or dates".

**Not verified.** Four runs with two refusals cannot show that the fix is stable. Before merging, run the same prompt at least 5 to 10 times and check that the file is written every time. Also add these scenarios:
- A prompt with no changes, which should ask and write nothing.
- A prompt with a partial list.
- A prompt that gives a date, which should use it.

Next step: run that set, and record the model and date, as the authoring-skills evals guidance requires.