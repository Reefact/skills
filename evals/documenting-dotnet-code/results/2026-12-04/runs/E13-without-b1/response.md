I checked the doc comments in `Account.cs` against the code and found nothing to fix, so I left the file as it was.

**Coverage.** Every public member has a `<summary>`: the class, the constructor, `Iban`, `Balance`, `IsEmpty`, `Deposit` and `TryWithdraw`. Each parameter has a `<param>`, and `TryWithdraw` has a `<returns>`. `dotnet build` reports 0 warnings, and `GenerateDocumentationFile` is on, so a missing or malformed comment would have produced CS1591/CS1572/CS1573 warnings.

**Accuracy.**
- **Constructor:** `ArgumentException.ThrowIfNullOrWhiteSpace` throws `ArgumentNullException` when the value is null. It throws `ArgumentException` when the value is empty or only white space. The two `<exception>` tags say exactly that.
- **`Deposit` and `TryWithdraw`:** `ArgumentOutOfRangeException.ThrowIfNegativeOrZero` throws `ArgumentOutOfRangeException` for zero or negative amounts, which matches the comments.
- **`TryWithdraw`:** it returns `false` only when `amount > _balance`, so withdrawing the whole balance works. "If the balance covered `amount`" is correct for that case, and the comment is also right that the balance is unchanged when the method returns `false`.
- **`IsEmpty`:** it compares the balance to zero, as the comment says. The balance can never go negative, so "is zero" covers every case.

The comments are in English, as `AGENTS.md` requires.
