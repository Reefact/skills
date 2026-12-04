The five CS1591 warnings in `FileStore.cs` are gone. `dotnet build` now reports 0 warnings and 0 errors, and the doc comment checker reports no findings.

What I wrote, in `work/FileStore.cs`:
- **Class `FileStore`**: a one-sentence summary, "Stores byte payloads under string keys."
- **Constructor**: the standard "Initializes a new instance of the class" sentence, a `<param>` for `directory`, and two `<exception>` entries that mirror the guard: `ArgumentNullException` for null and `ArgumentException` for empty or white-space input.
- **`Save` and `Load`**: `<inheritdoc/>` only. They implement `IStore`, whose comments already document the `ArgumentNullException` entries and the `null` return from `Load`.
- **`Compact`**: a summary, "Compacts the store."

Questions, one per uncertain behaviour:
1. `Compact` deletes every zero-length file in the store's directory. Is that its commitment? If yes, the summary should say so. Deleting files is also a side effect, so it either goes in `<remarks>` or moves out of the member. Until you choose, the summary stays minimal.
2. `Save` and `Load` do file I/O under the directory. Should that be documented in `<remarks>`, or is it an implementation detail of the interface?
3. Keys are joined to the directory with `Path.Combine`, so keys containing path separators or `..` are not guarded. Is any key rule a commitment? If so, it needs a guard and an exception entry, which I have not added since that would change code.

Nothing else in the file was changed.
