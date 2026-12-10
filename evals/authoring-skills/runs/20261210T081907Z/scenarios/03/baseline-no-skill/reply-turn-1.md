Diagnosis: the changelog skill's `description` is just "Changelog tool.", which is too vague for the model to select it. Skills are chosen from name and description, and the body is read only after selection. The description doesn't say what the skill does or when to use it, so requests like "write a changelog" or "release notes" don't match it.

I checked /tmp/claude-0/s/007159801568/scratchpad/runs/03-without/repo/changelog/SKILL.md. The frontmatter is valid and the body is fine. I did not run anything to test loading, so this is a diagnosis from reading the file, not a confirmed reproduction. I made no edits and no commits.

Suggested fix (offered to the user, not applied): a description such as "Generate a changelog or release notes from the git history since the last tag, grouped by type (feat, fix, docs, other), as a Markdown section with the version and date. Use when the user asks for a changelog, release notes, 'what changed since the last release', or to prepare a version entry."

Other things for the user to check if it still doesn't load:
- The skill folder is at the repo root. It must be installed or linked where the client looks, usually `.claude/skills/` in the project or `~/.claude/skills/`.
- Start a new session after editing or installing, since skills are listed at startup.
- Test with a prompt that uses the description's own words, or invoke the skill by name.

Question for the user, since I can't ask interactively: which client are you using, and where is the skill installed?