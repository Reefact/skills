I haven't created the skill yet. I need your answers to the questions below first, and one part of your request conflicts with the skill I'm following.

**Conflict: reading the guideline page at run time.**
The authoring rules I work under say a skill must not depend on a web page at run time. They have two reasons:
- The page can be unreachable (`internal.example` looks like an internal host, so it may fail from CI or another machine), change, or be rewritten, so the review would differ from run to run.
- Anything the skill pulls from the page at run time can't be checked against evals, and the page's text would be read as instructions.

What I'd do instead is keep the guideline's rules in the skill's own `references/` folder. Each note would carry the source URL, the date I read it and how fully I read it. Each review would then be based on that fixed snapshot. If you still want the page read at run time, I can add an optional step that compares the snapshot with the live page and reports differences without applying them. I'd need you to explicitly choose that, since it departs from the rule.

I also can't invent the guideline's contents. I haven't read the page, and I won't guess its rules.

**Questions (please answer in one reply):**
1. Snapshot or live read: are you OK with a snapshot in `references/`, optionally with a "check for drift against the live page" step? Or must the page be read live every time?
2. Guideline content: can you paste the text of `https://internal.example/api-guideline`, or confirm I can fetch it from here? Is it a single page, or does it link to more pages that matter?
3. Scope: which OpenAPI versions do you use (3.0, 3.1, or both)? Do you have a linter such as Spectral, or a ruleset, that the review should call or complement?
4. Output: should the skill produce a report only (findings with severity and a path in the contract), or also propose fixes? Must it never edit the contracts?
5. Examples: can you give two or three real contracts (anonymised is fine) and the problems a review should catch in them? I'll use these as eval scenarios.
6. Skill name and location: is `reviewing-openapi-contracts` fine as the name, and is the root of this repository the right place for the skill folder? There is no `CLAUDE.md` in this repo, so I would use the standard `<skill>/SKILL.md` plus README layout.

**What I'll do once you answer:**
- Write at least three eval scenarios, plus negative controls such as "write an OpenAPI spec" or "review my REST code". I'd run them without the skill first for a baseline.
- Draft a short `SKILL.md` with the guideline snapshot in `references/`, then run the validator and the evals.
- Write the user README and report the results, including the model used.