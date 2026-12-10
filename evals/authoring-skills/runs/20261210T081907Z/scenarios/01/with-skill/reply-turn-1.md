I haven't created the release-notes skill yet. The request leaves too much open to write it without guessing, and the authoring-skills skill says to ask grouped questions first and not to guess. I can't ask interactively, so the questions are below. I read only the skill's SKILL.md and listed the repo folder. The repo holds only `.gitkeep`, so there is no project code to infer from. I created and changed no files and made no commits.

**Questions (answer what you can; short answers are fine)**

1. **Project and audience**
   - What is the project (language, type, hosting)?
   - Who reads the release notes: end users, developers or API consumers, internal teams, or customers on a marketing page?
   - What tone and language should they use (for example English or French, formal or casual)?

2. **Inputs**
   - Where does the change information come from: git history, merged PRs or issues, a CHANGELOG file, or tickets in a tracker?
   - Do commits follow a convention such as Conventional Commits?
   - How should the skill pick the range of changes: since the last tag, between two given versions, or a date window?

3. **Output**
   - Where do the notes go: a `CHANGELOG.md` entry, a GitHub Release body, a docs page, or an email or announcement?
   - Is there a format to follow, such as Keep a Changelog, fixed sections (Added, Fixed, Breaking), or a template? Please share an example from a past release if you have one.
   - Do you use a versioning scheme such as SemVer?
   - Should entries link to PRs, issues or authors?

4. **Invariants**
   - What must never happen? Examples: inventing changes that are not in the sources, publishing or tagging a release, editing past entries, leaking internal ticket details or security fixes before disclosure.
   - Should breaking changes always be flagged?

5. **Realistic requests**
   - Give two or three requests you would actually make, for example "write notes for v2.3" or "summarize what changed since last Friday for customers".
   - Which neighbouring requests should not trigger the skill, such as a plain commit summary or a PR description?

**Planned next steps once you answer**
- Write at least three eval scenarios plus negative controls.
- Run a baseline without the skill, on a new `evaluation/<skill>-<UTC timestamp>` branch as the repo's CLAUDE.md requires.
- Draft the minimal skill and validate it with `scripts/validate_skill.py`.
- Run the evals with the skill and report the results with the model and date.