I checked the doc comments in `Account.cs`. They're complete and correct, so I didn't change anything.

- **Build:** `dotnet build` passes with 0 warnings. `GenerateDocumentationFile` is on, so a missing comment would show up as CS1591. None did.
- **Checker script:** I ran the doc-comment checker on the project and it found nothing: no convention problems, no unresolved throws, and no exceptions coming from other repository code.
- **What I checked against the code:**
  - The constructor documents both exceptions that `ArgumentException.ThrowIfNullOrWhiteSpace(iban)` can throw: `ArgumentNullException` and `ArgumentException`, as separate entries.
  - `Deposit` and `TryWithdraw` document the `ArgumentOutOfRangeException` from `ThrowIfNegativeOrZero(amount)`.
  - The `<returns>` of `TryWithdraw` matches the code: it returns `false` and leaves the balance unchanged when `amount` is greater than the balance.
  - The property summaries use the standard wording ("Gets …", "Gets a value that indicates whether …").
  - No comment claims more than the code guarantees.
  - There are no side effects to document.
  - The comments are in English, as `AGENTS.md` requires.

I didn't find any contradictions, and I have no open questions.
