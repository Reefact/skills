I fixed the five CS1591 warnings in `FileStore.cs`. `dotnet build` now reports 0 warnings, and the doc-comment check finds nothing to fix. I added comments only and didn't change any code.

**What I wrote**
- `FileStore`: the summary says it "Stores byte payloads under string keys in a directory of the file system."
- Constructor: the standard "Initializes a new instance" summary and a `<param>` for `directory`. It has two separate `<exception>` entries, both coming from the `ThrowIfNullOrWhiteSpace` guard. `ArgumentNullException` covers `null`, and `ArgumentException` covers an empty or white-space-only string.
- `Save` and `Load`: `/// <inheritdoc/>` only. They implement `IStore`, and the `IStore` comments already describe their behaviour, including the `ArgumentNullException` guards and `Load` returning `null` when nothing is stored.
- `Compact`: the summary says it "Deletes the empty files in the store's directory."

**What I left out on purpose**
I didn't document I/O exceptions raised by .NET itself, such as a missing directory, an invalid key or access denied. They come from the framework rather than from `FileStore`. Tell me if you want any of them listed as part of the contract.

**Questions**
1. `FileStore` constructor: it accepts any non-blank string and never checks that the directory exists. Should the caller have to pass an existing directory? If so, the `directory` parameter will say so, along with what happens if they don't. That could be "the behaviour is unspecified", or a specific exception callers can rely on.
2. `Save`/`Load`: the key is used directly as a file name inside the directory. A key like `sub/x` or `../x` therefore points to a different place, and characters that are invalid in file names fail. Is "the key is a file name in the directory" a promise to callers? If so, the class summary will say so and state which keys are valid.
3. `Compact`: it deletes every empty file in the directory, including files the store didn't write. It also removes a payload saved as an empty array, so a later `Load` returns `null` instead of an empty array. Is that intended? If so, the summary will say that keys saved with an empty payload are removed. If not, the code should change. I haven't changed it.
