---
name: release-note-writer
description: Writes release notes as RELEASE_NOTES.md from a list of changes provided by the user. Use when the user asks for release notes or a changelog entry for a version.
---

# Release note writer

Write `RELEASE_NOTES.md` from the changes the user gives you, in the same turn.

Group the changes under Added, Changed, Fixed, one line per change, in the imperative. Never
invent a change, a version or a date. Leave out the date, audience, contributors and tracker
links when not given, and never ask for them before writing. Ask a question instead of writing
only when no change at all was given.
