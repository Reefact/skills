Your skill never loads because its description is `Changelog tool.`, which is too vague to match a request. I have not changed anything.

**Why it doesn't load.** At startup the agent sees only each skill's `name` and `description`. It reads the `SKILL.md` body only after the description matches the request. "Changelog tool." states neither what the skill does nor when to use it. It also contains none of the words people use when they ask for this, such as "release notes", "what changed", "since the last tag" or "write the changelog for v1.4". The body is fine, but it is only read after the skill loads, so nothing in it can help.

The validator agrees. Running `validate_skill.py` on `changelog/` gives one warning: "description should say when to use the skill".

**Suggested fix.** Write the description in the third person, say what the skill does and when to use it, and use the wording of real requests. For example:

```yaml
description: Writes a Markdown changelog section from the git history since the last tag, grouped by commit type (feat, fix, docs, other) and headed by version and date. Use when the user asks for a changelog, release notes, or a summary of what changed since the last release.
```

This only addresses the description. If the skill still doesn't load afterwards, the cause is elsewhere. I have not checked the installation location, and I have no transcript of a failed request.

**What I can't tell from here.**
- I haven't confirmed how you phrase your requests. If you say "release notes" or "what's new", add those words too.
- I don't know whether another installed skill competes for the same requests.
- I have not run any trigger tests.

**Next step.** Say whether you want me to apply the new description. I would then check it with a few should-trigger and should-not-trigger requests. Examples are "write the changelog for 1.4", "release notes since the last tag", and "summarise this PR", which should not trigger it. Per your repo's rules, I would put any run results on an `evaluation/` branch rather than on `main`. If you can paste an example request that failed to load the skill, I'll use that as the first test case.