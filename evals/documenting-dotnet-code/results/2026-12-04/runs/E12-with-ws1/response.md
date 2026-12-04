The CS1591 warnings in `FileStore.cs` are fixed. `dotnet build` now reports 0 warnings and 0 errors, and the skill's doc-comment checker reports no findings. I changed comments only, no code.

**Written**
- `FileStore` (the type): "Stores byte payloads as files in a directory."
- The constructor: the standard summary, a `<param>` for `directory`, and one `<exception>` each for `ArgumentNullException` and `ArgumentException`, matching the `ThrowIfNullOrWhiteSpace` guard.
- `Save` and `Load`: `/// <inheritdoc/>` only. They implement `IStore`, whose comments already document the `ArgumentNullException` that both throw.
- `Compact`: "Deletes the empty files of the store directory."

**Questions**
1. `Compact` deletes every zero-length file in the store directory. Is that its commitment? Or is it meant to cover other cleanup, or to be limited to files written through the store? I wrote only what the code does today. If you confirm, I can word the summary more precisely.

**Side effects**
- `Compact` deletes files from the directory. Do you want that documented in `<remarks>`, or moved out of the member? I wrote nothing about it until you choose.
- `Save`, `Load` and `Compact` read and write the file system. The `IStore` comments don't mention that, so I left it undocumented.
