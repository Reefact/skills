I audited `pdf-helper` and changed nothing, because the skill's Audit path says to report first and wait for your agreement. I read `authoring-skills` and followed its Audit path. I did not run any evals, so the causes below are inferred from the text.

**Validator results** (`validate_skill.py` on `repo/pdf-helper`): no errors and three warnings.
- The description is not in the third person.
- The description does not say when to use the skill.
- The body is 430 lines, approaching the 500-line limit.

**Why it is bloated**
- `SKILL.md` is 434 lines, but only about 15 lines carry real content.
- 35 sections, "Step 1: detailed procedure 1" through "Step 35", are the same 10-line template with only the step number changed.
- Five lines repeat verbatim in every section: "Open the file…", "NEVER continue if anything looks unusual; ALWAYS ask…", "Remember that this is critical…", "If the PDF is large, be patient…" and "Report any warning verbatim…".
- The real content is limited to one `pdftotext file.pdf out.txt` command and a few checks: file exists, is a PDF, is readable, output exists and is non-empty.
- There is also a "What is a PDF?" history paragraph, which the model already knows.
- The steps have no actual content, so each "run the relevant command for step N" points at nothing.

**Why the agent ignores it**
1. **Overbroad description.** "ALWAYS use this skill for anything involving documents, files, PDFs, forms, reports or text" is an overstated trigger that fits almost any task. "I can help you with PDFs!" is first person, and "It does lots of useful things" says nothing. This is likely the cause of the unreliable triggering, though I did not test it.
2. **Contradictory, overstated rules.** "ALWAYS read this ENTIRE file before ANYTHING", "NEVER skip a step" and "ALWAYS ask the user before every action" turn each step into a confirmation loop. The skill asks for confirmation roughly 70 times, and an agent working autonomously will drop a skill that behaves this way. The steps also ask the agent to repeat the "first section" checks at each step, so the same checks run 35 times.
3. **Wasted context.** An agent that follows the skill spends its context re-reading the same boilerplate, and the one useful command is buried in it.

**Proposed fix**, which I have not applied
- Rewrite the description in the third person with what and when. Example: "Extracts text from PDF files with pdftotext and checks the result. Use when the user asks to read, extract or convert text from a PDF file." Add other PDF tasks only if you confirm they belong.
- Cut `SKILL.md` to about 15–25 lines:
  - One goal line.
  - The extraction command, with a note to install poppler if it is missing.
  - One short check list: file exists and is a PDF, output exists and is not empty.
  - A single rule to stop and report if something looks wrong, such as an unreadable file or empty output.
- Delete the 35 template steps, the "What is a PDF?" section and the global "ask before every action" rule. A confirmation is worth keeping only before something destructive, such as overwriting an existing output file.
- Because this is a behaviour change, `CLAUDE.md` says it must be checked against evals before it goes on `main`. Before the rewrite, the Create/Fix path calls for at least three scenarios (for example "extract the text of report.pdf", an unreadable or non-PDF file, and an empty output) plus negative controls such as "edit a Word document" or "summarise this text", which must not trigger the skill. Run a baseline of the current skill first, then the new one, on a `evaluation/pdf-helper-<run-id>` branch.

**Questions for you**
- What should the skill cover beyond text extraction? The name and the "forms" mention suggest more, but the body contains only `pdftotext`, and I won't invent features.
- Do you want confirmation before any action, or only before destructive ones?
- Should I go ahead with the rewrite and the evals?

No files were modified, committed or pushed. The path I read was `/tmp/claude-0/s/007159801568/scratchpad/runs/02-with/repo/pdf-helper/SKILL.md`.