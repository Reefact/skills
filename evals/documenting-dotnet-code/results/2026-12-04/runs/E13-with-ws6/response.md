I checked every doc comment in `Account.cs` and changed nothing: they are already complete and match the code.

- **Build and script:** `dotnet build` gives 0 warnings and 0 errors with `GenerateDocumentationFile` on, so no member is missing a required comment. The skill's doc-comment checker reports no findings, no unresolved throws and no exceptions thrown by other repository code.
- **Members covered:** the class, the constructor, `Iban`, `Balance`, `IsEmpty`, `Deposit` and `TryWithdraw`.
- **Exceptions:** each guard has its own `<exception>` entry. The constructor documents `ArgumentNullException` and `ArgumentException` separately. `Deposit` and `TryWithdraw` both document `ArgumentOutOfRangeException` for a zero or negative amount.
- **`TryWithdraw`:** `<returns>` says it returns `true` and debits when the balance covers the amount, and otherwise returns `false` with the balance unchanged. That is what the code does, including the case where the amount equals the balance.
- **Wording and language:** the summaries follow the standard phrasings, and the comments are in English as `AGENTS.md` requires.
- **Left out on purpose:** nothing in the comments describes thread safety, rounding or how the balance is stored, because no source states those as commitments.

I found no side effects, contradictions or open questions.
