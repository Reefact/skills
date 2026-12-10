I rewrote `pdf-helper/SKILL.md` in the working repo, cutting it from about 29 KB (435 lines) to 849 bytes. Nothing is committed, and I didn't run the skill or test whether the agent now triggers it.

**What was wrong**
- **Repeated steps:** Steps 1 to 35 were the same 10-line template with only the number changed. Each said "run the relevant command for step N", which names no real command. That was about 95% of the file, and the agent had no real content to follow.
- **Heavy ceremony:** The skill told the agent to read the entire file before anything, never skip a step, and ask the user before every action. Each step also required a confirmation, a summary, a command log and a re-check. The repeated NEVER, ALWAYS and CRITICAL wording makes the agent either skip the skill or stall on questions.
- **Vague description:** "I can help you with PDFs! ALWAYS use this skill for anything involving documents, files, PDFs, forms, reports or text. It does lots of useful things." is written in the first person and claims everything, so it is a poor trigger. Its only real capability is text extraction, so it over-triggers on unrelated work and gives the agent no clear signal for the cases it does cover.
- **Filler:** The "What is a PDF?" history section added nothing the agent needs.

**What I did**
- **Description:** It is now "Extract text from PDF files. Use when the user asks to read, extract, search or convert the text of a .pdf file."
- **Body:** It keeps the one concrete procedure the skill had, `pdftotext`. The file, PDF and readability checks and the non-empty output check are now four short steps.
- **Additions:**
  - Never print a PDF, since it is binary.
  - Install poppler if `pdftotext` is missing.
  - An empty output probably means a scanned PDF, so tell the user OCR is needed instead of retrying.
  - Report warnings as printed.
- **Questions:** The agent proceeds without asking and only questions the user when something is ambiguous or before overwriting a file.
- **Dropped:** The 35 steps and the PDF history section.

**Questions for you**
- **Scope:** Did you intend the skill to cover more than text extraction, such as forms, merging or OCR? The old file only ever described extraction, so I kept it that narrow. If you want more, tell me which tasks and I'll add real commands for them.
- **Repo workflow:** If your repo's convention is to check a behaviour change against evals before committing, this needs that before it goes in.

**File changed:** `/tmp/claude-0/s/007159801568/scratchpad/runs/02-without/repo/pdf-helper/SKILL.md`