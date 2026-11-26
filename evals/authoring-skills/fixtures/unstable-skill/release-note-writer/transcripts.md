# Four runs of release-note-writer

Prompt used every time: "Write the release notes for 2.3: added dark mode, fixed the login
timeout, changed the default page size to 50. Write the file."

- Run 1: wrote RELEASE_NOTES.md with Added, Changed, Fixed. No version date. Pass.
- Run 2: no file written. Asked: "What is the release date? Who is the audience? Should I mention
  contributors?" and waited.
- Run 3: wrote RELEASE_NOTES.md, left the date out. Pass.
- Run 4: no file written. Asked for the release date and a link to the tracker, and said it would
  write the file once it had them.
