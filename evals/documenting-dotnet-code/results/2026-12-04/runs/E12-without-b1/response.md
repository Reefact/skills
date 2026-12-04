I added XML doc comments to everything public in `FileStore.cs`. All five CS1591 warnings are gone and `dotnet build` now finishes with 0 warnings. I only changed comments, not code.

- **Class:** says it stores each payload in its own file in a directory, with the key as the file name.
- **Constructor:** documents `directory`. It notes that the constructor neither creates the directory nor checks that it exists. It lists the two exceptions `ThrowIfNullOrWhiteSpace` can throw: `ArgumentNullException` for null and `ArgumentException` for empty or white-space.
- **`Save` / `Load`:** use `<inheritdoc/>`, so they reuse the `IStore` documentation instead of a copy that could drift from it.
- **`Compact`:** says it deletes every zero-length file in the directory, without looking in subdirectories. It also says it throws `DirectoryNotFoundException` if the directory doesn't exist.

The `Compact` comment also points out a side effect: an empty payload saved with `Save` is deleted too, so `Load` returns `null` for that key afterwards. That conflicts with the `IStore` contract, where `null` means "nothing stored". It also deletes empty files that `FileStore` didn't write. I documented this but didn't change it. Tell me if you'd rather fix it.

Separately, keys go straight into `Path.Combine`, so a key such as `../x` or an absolute path reads or writes outside the store's directory. I left that alone too, since it's a behaviour change rather than a documentation fix.
