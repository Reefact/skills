The changelog skill never loads because its description is just "Changelog tool." and it says nothing about what the skill does or when to use it. I changed nothing, so the repo is untouched.

**Why it doesn't load.** The agent only sees each skill's name and description at startup, and reads the SKILL.md body after the description matches the request. This description has no trigger wording (changelog, release notes, since last tag, what changed). The skill's own validator confirms it with one warning: "description should say when to use the skill".

**Suggested fix** (not applied), in the third person:
```yaml
description: Writes a Markdown changelog section from the git history since the last tag, grouped by commit type (feat, fix, docs, other) and headed by version and date. Use when the user asks for a changelog, release notes, or a summary of what changed since the last release.
```

**What I can't tell.**
- I haven't confirmed how the user phrases their requests, so they may want extra wording such as "release notes" or "what's new".
- I don't know if another skill competes for the same requests.
- I didn't check the installation location, and I have no transcript of a failed request.
- If the skill still doesn't load after the description is fixed, the cause is elsewhere.

**Next step.** I left the question for the user: apply the description change, then test it with a few should-trigger and should-not-trigger requests. Any eval results would go on an `evaluation/` branch, not `main`. A failing example request from the user would be the first test case.

I read `/tmp/claude-0/s/007159801568/scratchpad/runs/03-with/repo/changelog/SKILL.md` and ran the authoring-skills validator on it. I did not commit or push anything.