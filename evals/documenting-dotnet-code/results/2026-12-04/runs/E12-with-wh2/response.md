I fixed the five CS1591 warnings in `FileStore.cs`. The build now succeeds with no warnings, and the documentation checker script reports no findings.

Changes, all in `work/FileStore.cs`:
- `FileStore` (class): summary stating that it stores byte payloads under string keys, as files in a directory.
- `FileStore(string directory)` (constructor): summary, `<param>`, and two `<exception>` entries, `ArgumentNullException` and `ArgumentException`, matching the guard `ArgumentException.ThrowIfNullOrWhiteSpace`.
- `Save` and `Load`: `<inheritdoc/>` only. Both behave as `IStore` describes, including the `ArgumentNullException` entries, so no full comment is needed.
- `Compact()`: summary "Deletes the empty files in the directory of the store."

I did not change any code. The only edit is the added comments.

Side effects: none beyond what each member exists for. `Compact` deletes files, and its summary states that.

Contradictions: none found.

Questions: none.
