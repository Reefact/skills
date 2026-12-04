I reviewed every doc comment in `Account.cs` against the code and made no changes, because they are already complete and correct.

- **Coverage:** the class, the constructor, `Iban`, `Balance`, `IsEmpty`, `Deposit` and `TryWithdraw` all have a summary. The constructor and both methods also document their parameters, and `TryWithdraw` documents its return value.
- **Exceptions match the code:**
  - The constructor uses `ThrowIfNullOrWhiteSpace`, which throws `ArgumentNullException` for null and `ArgumentException` for empty or white-space input. Both are documented.
  - `Deposit` and `TryWithdraw` use `ThrowIfNegativeOrZero`, so both correctly document `ArgumentOutOfRangeException` for zero or negative amounts.
- **`TryWithdraw` return value:** it returns false and leaves the balance unchanged when `amount > _balance`. It returns true otherwise, so a withdrawal of exactly the balance succeeds. The doc ("if the balance covered the amount") agrees with that.
- **Build:** `dotnet build` succeeds with 0 warnings and 0 errors. The project has `GenerateDocumentationFile` on, so a malformed `cref` or `paramref` would have shown up as a warning.
- **Language:** the comments are in English, as `AGENTS.md` asks.

If you want more than this, I could add `<remarks>` on `TryWithdraw` or `Deposit`, for example noting that they are not thread-safe. I held back because the existing docs are accurate as they stand.
