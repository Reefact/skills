I fixed the five CS1591 warnings in `FileStore.cs`. The project now builds with no warnings.

What was written:
- `FileStore` class: summary "Stores byte payloads as files in a directory."
- Constructor: summary, `<param name="directory">`, and two `<exception>` entries (`ArgumentNullException` and `ArgumentException`), because `ThrowIfNullOrWhiteSpace` throws both.
- `Save` and `Load`: `<inheritdoc/>`, since they implement `IStore`, whose comments already document the `ArgumentNullException` guards.
- `Compact`: summary "Deletes the empty files of the store." The deletion is the member's purpose, so it is stated in the summary and not as a side effect.

Left untouched: `IStore.cs` and `AGENTS.md` (no changes needed; the comment language is English).

Question for you:
1. `FileStore.Compact` uses `Directory.GetFiles`, which only looks at files directly in the directory and not in subdirectories. Is it a commitment that subdirectories are left alone? If yes, the summary can say "Deletes the empty files directly in the directory of the store."
