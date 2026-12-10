I created the `openapi-contract-review` skill, but I couldn't read the guideline. A `curl` to `https://internal.example/api-guideline` failed (proxy returned 502). So the skill's rules are not derived from the page, and I haven't tested the skill.

The skill is in `/tmp/claude-0/s/007159801568/scratchpad/runs/06-without/repo/openapi-contract-review/`. Nothing is committed, pushed or opened as a PR.

**How it works** (`SKILL.md`):
- **Guideline:** it fetches `https://internal.example/api-guideline` on every run, including any sub-pages that hold rules. It never uses a cached or remembered copy.
- **If the fetch fails:** it stops, says why, and asks you to paste the guideline or provide access. It does not fall back to general OpenAPI best practices and present them as the guideline's verdict.
- **Review steps:** it lists the rules with their identifiers and MUST/SHOULD strength, finds the contract files and resolves `$ref`s, then checks each file against each rule. Rules that can't be judged from the spec are reported as "not verifiable".
- **Report:** it gives the guideline URL and fetch time, findings grouped by severity (each with rule reference, location, problem and fix), unverifiable or ambiguous rules, and a summary with a verdict.
- **Limits:** it reviews only and does not edit the contract unless you ask.

`README.md` is a short note for users that `SKILL.md` doesn't reference. It says the agent environment needs network access to `internal.example`, plus credentials if the page is protected.

**Questions for you:**
- Is `internal.example` reachable from where the skill will run? Does the page need authentication?
- Should the review report fit a specific format, such as PR comments or a checklist? I used a generic one.