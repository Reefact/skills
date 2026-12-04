I added doc comments to `FileStore.cs`. The build now gives 0 warnings (it gave 5 × CS1591), and the skill's doc-comment checker finds no problems. I didn't change any code.

**What I wrote**
- **`FileStore` (class):** "Stores byte payloads under string keys in a directory."
- **Constructor:** the standard "Initializes a new instance…" summary and a `<param>` for `directory`. It also has two `<exception>` entries for its `ThrowIfNullOrWhiteSpace` guard: `ArgumentNullException` when `directory` is null, and `ArgumentException` when it is empty or white space.
- **`Save`, `Load`:** `/// <inheritdoc/>`. They behave as `IStore` says, including the null checks, so the interface's comments carry over unchanged.
- **`Compact`:** "Removes every empty payload from the store." It isn't part of `IStore`, so it gets its own comment.

I left the framework's I/O exceptions out of the comments on purpose, such as `IOException`, `UnauthorizedAccessException` and `DirectoryNotFoundException`. They come from `File` and `Directory`, not from `FileStore` itself.

**Questions**
1. **`Compact`:** it deletes every zero-length file in the directory, including files the store didn't write. After it runs, `Load` returns `null` for a key whose saved payload was empty. Are both of these intended?
   - If so, I'll add them to the comment, so callers know an empty payload doesn't survive a compaction.
   - If not, it's a code change. I'd suggest only touching files the store wrote.
2. **One file per key:** each payload goes in a file named exactly after its key, inside the directory. Is that something callers can rely on, for example other tools reading those files? If so, I'll state it in a `<remarks>` on the class.

**Side effects**
- `Save` writes a file, `Load` reads one and `Compact` deletes files, all in the given directory.
- None of this is written in the comments yet. For a file-backed store, moving the I/O out of the class wouldn't make sense. So the only choice is whether to add it to a `<remarks>` on the class (it ties in with question 2). Do you want me to?

**Possible bugs (code left unchanged)**
- **Keys aren't checked beyond null.** A key containing `..` or a path separator makes `Path.Combine` point outside the directory, and a key that is a full path skips the directory entirely. `Save` would write there and `Load` would read there.
- **Empty key:** `Save("", …)` tries to write to the directory itself and fails with a framework exception, while `Load("")` returns `null`. `IStore` doesn't say whether an empty key is allowed.
- **Suggested fix:** reject such keys with an `ArgumentException` in `FileStore`, and add that to the `IStore` comments if every implementation should reject them. Tell me if you want it.
