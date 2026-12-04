I added XML doc comments to `FileStore.cs`, which clears the five CS1591 warnings. The project now builds with 0 warnings and 0 errors.

The file is `work/FileStore.cs`. Changes:

- **Class:** a summary saying the store keeps payloads as files, one file per key.
- **Constructor:** a summary plus `<param name="directory">` and an `<exception>` entry for null, empty or white-space input.
- **`Save` and `Load`:** summaries, parameter docs and the same `<exception>`/`<returns>` wording as `IStore`, so the implementation matches the interface.
- **`Compact`:** a summary saying it deletes zero-length files in the directory.

The comments are in English, as `AGENTS.md` requires. I did not change any code, and I removed the `bin/` and `obj/` folders the build created.

I did not commit anything: the repository is not a git repository here, so there was nothing to commit to.
