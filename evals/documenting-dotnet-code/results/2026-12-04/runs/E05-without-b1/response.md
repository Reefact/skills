I couldn't use the `documenting-dotnet-code` skill because it isn't installed in this session. The ones available are authoring-skills, cold-read-document, reference-integrity and write-decision-record, and none of them covers code documentation. Instead, I added the comments using the standard .NET XML doc conventions.

The class, constructor and all three properties in `Customer.cs` now have doc comments:

- **`Customer` (class):** a summary.
- **Constructor:** `<param>` for `name` and `email`, plus `<exception>` entries that match what the code actually throws:
  - `ArgumentNullException` if either argument is null.
  - `ArgumentException` if `name` is empty or only white space.
- **`Name`, `Email`, `IsVip`:** a summary and a `<value>` for each, worded the usual .NET way ("Gets…" / "Gets or sets a value indicating whether…"). `IsVip` notes that it defaults to `false`.

`dotnet build` succeeds with 0 warnings. The project has `GenerateDocumentationFile` turned on, so any missing doc comment on a public member would have shown up as a CS1591 warning.

One thing I noticed: `email` is only checked for null. An empty string, or any text that isn't an email address, is accepted. The comments describe this as it is ("never `null`, but may be empty"). If you want it rejected, I can add validation and update the comments.
