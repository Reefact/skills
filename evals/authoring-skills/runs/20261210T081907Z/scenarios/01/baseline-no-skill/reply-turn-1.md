I created a `release-notes` skill in the repo at `/tmp/claude-0/s/007159801568/scratchpad/runs/01-without/repo/release-notes/`. Nothing is committed or pushed, as the run rules require. I haven't tried the skill on a real release, so it is untested.

The repo was empty (only `.gitkeep`), so I knew nothing about your project. The skill is therefore generic rather than tailored to your project's conventions.

The folder holds two files:
- **`SKILL.md`**: it has frontmatter with a trigger description. It tells the agent to work out these steps in order:
  1. Work out the release range, version, date and audience, and follow any existing `CHANGELOG.md` or GitHub release format. It stops and asks if it can't determine the range or version.
  2. Collect the changes from commits, merged PRs (via `gh` if available) and diffs, and check for breaking changes.
  3. Select and group them under fixed headings: Breaking changes, New features, Improvements, Bug fixes, Security, Deprecations and Upgrade notes.
  4. Write each entry from the reader's point of view, with real PR, issue and contributor references only and nothing invented.
  5. Use a default markdown template if the project has none.
  6. Show the draft in the reply and list the range used, what was excluded, and open questions.

  It never tags, releases or commits on its own.
- **`README.md`**: a short user-facing description with install and usage instructions. `SKILL.md` doesn't reference it.

Questions for you, since I couldn't ask interactively:
1. Who is the main audience: end users, API or library consumers, or operators? I defaulted to end users.
2. Do you have an existing changelog or release format, such as `CHANGELOG.md`, GitHub Releases, or a language other than English, that the skill should hard-code instead of detecting?
3. Should the skill write the notes to a file, or only show a draft? I defaulted to a draft only.
4. Is the project hosted on GitHub? That decides whether the `gh` integration is useful.