I reviewed the doc comments in `Account.cs` against the code, and they are already complete and correct, so I made no changes.

What I checked:

- The type summary, the constructor, and each member have a summary.
- The constructor's `<param>` and both `<exception>` entries match the code. `ArgumentException.ThrowIfNullOrWhiteSpace` throws `ArgumentNullException` for null and `ArgumentException` for empty or white-space input.
- `Deposit` and `TryWithdraw` document `ArgumentOutOfRangeException` for zero or negative amounts, which matches `ArgumentOutOfRangeException.ThrowIfNegativeOrZero`.
- `TryWithdraw`'s `<returns>` matches its behaviour: `true` with a debit, or `false` with the balance unchanged.
- `Balance` and `IsEmpty` are described accurately.
- The `<see cref>` references resolve.

I also built a copy of the project with `GenerateDocumentationFile` enabled (the setting in `Lib.csproj`). The build succeeded with no XML documentation warnings. I built the copy in the scratchpad so the repository has no new `bin/` or `obj/` folders.

The file is at `work/Account.cs`.
