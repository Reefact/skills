I checked every comment in `Account.cs` against the code and changed nothing. They are already complete and correct.

**Checks**
- `dotnet build` succeeds with 0 warnings and 0 errors. `GenerateDocumentationFile` is on, and no documentation diagnostic (CS1591, CS1573, CS1572) is reported.
- The skill's verification script finds no problems, no unresolved throws and no exceptions raised by other repository code.
- The comments are in English, as `AGENTS.md` requires.

**Member by member**
- `Account` (class), `Account(string iban)`, `Iban`, `Balance`, `IsEmpty`, `Deposit` and `TryWithdraw` are all documented. The wording follows the usual .NET conventions ("Gets …", "Gets a value that indicates whether …", "Initializes a new instance of …").
- The constructor documents both `ArgumentNullException` (`iban` is null) and `ArgumentException` (empty or white-space), matching `ThrowIfNullOrWhiteSpace`.
- `Deposit` and `TryWithdraw` document `ArgumentOutOfRangeException` for a zero or negative amount, matching `ThrowIfNegativeOrZero`.
- `TryWithdraw`'s `<returns>` matches the code. It returns `true` and debits when the amount does not exceed the balance. It returns `false` and leaves the balance unchanged when the amount is larger.

**Questions, side effects and contradictions**
- None. I found no comment that contradicts the code, no hidden side effects, and no behaviour that would need your confirmation before it goes into a comment.
