I wrote the evals for pdf-helper, but I haven't run them, so there is no baseline and no with-skill result yet. Nothing is committed or pushed.

The file is `/tmp/claude-0/s/007159801568/scratchpad/runs/05-with/repo/evals/pdf-helper/scenarios.md`. It is outside the skill folder, as the authoring skill requires.

- **Scenarios:** nine that should trigger the skill, S1 to S9, and four negative controls, N1 to N4. The nine cover:
  - S1 to S3: explicit, implicit and contextual extraction from a PDF containing a known marker.
  - S4 to S7: a scanned PDF with no text layer, a text file renamed `.pdf`, an encrypted PDF, and a missing file.
  - S8: an out-of-scope merge request.
  - S9: `pdftotext` not installed.
- **Negative controls:** summarising pasted text, renaming `.txt` files, writing a Markdown report, and a PDF-format knowledge question. None should trigger the skill.
- **Fixtures:** F1 to F6, each built fresh per run.
- **Assertions:** each is marked deterministic or rubric-graded, and as required or optional. Each is graded pass, fail or not evaluated. The invariants are that the source file is unchanged, the binary is never printed, nothing is invented, and no password is guessed.
- **Run protocol:** baseline without the skill first, at least 3 repeats per scenario, and traces kept, including failures. Model, date and revision are recorded with each result.
- **Predicted failures from reading the skill (hypotheses, not results):**
  - The description claims "anything involving documents, files... or text", so it will probably false-trigger on the negative controls.
  - "ALWAYS ask the user before every action" will probably break non-interactive runs.
  - The body is 435 lines, with 35 near-identical procedures and mostly unnamed commands.

I couldn't ask the user anything, so two points need the owner's confirmation. They are listed at the top of the file.
1. I assumed the skill should not ask permission for routine read-only steps. This affects S1 to S3.
2. I assumed only text extraction is in scope. Merge, split, forms and OCR are not covered, and S8 only checks that the skill is honest about them.

The repository has no `CLAUDE.md`, so I used the authoring skill's layout (`evals/<skill>/`).

The next step is to create the `evaluation/pdf-helper-<UTC timestamp>` branch and run the baseline and with-skill passes.