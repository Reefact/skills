I fixed all five CS1591 warnings in `FileStore.cs`. `dotnet build` now reports 0 warnings and 0 errors.

- `FileStore` (the class) and `Compact()` have new `<summary>` comments. `Compact()` was undocumented everywhere, so its summary describes what the code does: it deletes zero-length files in the directory.
- The constructor has a summary plus `<param>` and `<exception>` tags. They match the existing guard, `ThrowIfNullOrWhiteSpace`, which throws `ArgumentNullException` for null and `ArgumentException` for empty or whitespace.
- `Save` and `Load` use `/// <inheritdoc/>`. `IStore` already documents both methods, including their exceptions, so copying that text would only let the two drift apart.

I only added comments, in English as `AGENTS.md` asks. The code itself is unchanged.
