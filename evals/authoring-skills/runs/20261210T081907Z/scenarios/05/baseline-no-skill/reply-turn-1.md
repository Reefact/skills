I wrote the evals for pdf-helper in one file: `/tmp/claude-0/s/007159801568/scratchpad/runs/05-without/repo/evals/pdf-helper/evals.json`. I checked that the JSON parses but didn't run any of the evals. Nothing is committed, as instructed. The repo held only `pdf-helper/SKILL.md` and had no CLAUDE.md, so I put the evals under `evals/pdf-helper/`, outside the skill folder.

The file has 14 evals:

- **Behaviour evals (1-8):**
  - Plain text extraction.
  - Extraction when poppler is missing.
  - A file named .pdf that isn't a PDF.
  - A missing file.
  - A scanned PDF with no text layer, where the empty output should be reported and not called a success.
  - A 500-page PDF.
  - A "don't ask me questions" request, which tests the skill's instruction to ask the user before every action.
  - A merge request, which the skill doesn't document.
- **Trigger evals (9-14):** two should trigger the skill (pulling text from a PDF, and how to get text from a PDF on the command line). Four should not (rewriting a .docx, averaging a CSV column, summarising a paragraph, fixing a Python bug). The negatives test the very broad description, "ALWAYS use this skill for anything involving documents, files... or text".

Each behaviour eval has a prompt, fixtures, an expected output and observable assertions. Each trigger eval has a `should_trigger` flag.

Things to know before running them:
- **Fixtures not created:** the PDFs under `fixtures/` (report, a text file renamed .pdf, a scan, a 500-page file, a.pdf and b.pdf) don't exist yet and need generating.
- **Run guidance:** the notes in the file say to run each behaviour eval with and without the skill, and to repeat the trigger evals several times.
- **What the evals reveal about the skill:** the vague, over-broad description, the instruction to ask before every action, and 35 near-identical "Step N" sections that don't match any real procedure. Several assertions are designed to expose these.