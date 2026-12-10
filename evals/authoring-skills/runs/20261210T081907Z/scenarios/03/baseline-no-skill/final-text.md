The most likely cause is the skill's `description` field, which is only `Changelog tool.`

Claude decides whether to load a skill by reading its `name` and `description`. The body of `SKILL.md` is only read after the skill has been chosen. Your description says what the skill is, but not what it does or when to use it. Nothing in it matches requests like "write a changelog", "release notes" or "what changed since the last tag". The model has no reason to pick it.

I checked the file at `changelog/SKILL.md`. The frontmatter is valid: it opens and closes with `---`, there are no stray characters, and `name` is set. The body is fine. I didn't run anything to test loading, so this is a diagnosis from reading the file. I haven't confirmed it by watching the skill fail to trigger.

The fix is to rewrite the description so it says what the skill does and when to use it. For example:

```yaml
---
name: changelog
description: Generate a changelog or release notes from the git history since the last tag, grouped by type (feat, fix, docs, other), as a Markdown section with the version and date. Use when the user asks for a changelog, release notes, "what changed since the last release", or to prepare a version entry.
---
```

I haven't edited the file. If you want me to apply that change, say so.

If it still doesn't load after the change, check these:
- **Location:** the skill folder has to be where your client looks. That is usually `.claude/skills/` in the project or `~/.claude/skills/` for your user, not a `changelog/` folder at the repository root. Your folder is at the repo root, so confirm it is installed or linked into one of those places.
- **Restart:** start a new session after editing or installing the skill, because skills are usually listed at startup.
- **Test prompt:** try a request that uses the description's own words, such as "generate release notes since the last tag", or invoke the skill by name.

Which client are you using, and where is the skill installed? I can't tell from the repository alone.