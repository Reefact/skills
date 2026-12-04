I checked the doc comments in `Account.cs` against the contract rules and found nothing to change, so I left the file untouched.

- The project builds with 0 warnings and 0 errors, so no documentation diagnostics are raised.
- All five members (the constructor, `Iban`, `Balance`, `IsEmpty`, `Deposit`, `TryWithdraw`) have a comment.
- The `ArgumentNullException` and `ArgumentException` entries on the constructor match the guards it calls. `Deposit` and `TryWithdraw` document their `ArgumentOutOfRangeException` guard. The `<returns>` of `TryWithdraw` covers both the true and false cases, including that the balance is unchanged on false, which the early return shows.
- The verification script reports no findings, no unresolved throws and no case C candidates.
- The comments are in English, as `AGENTS.md` requires.

There are no side effects and no contradictions, and I have no questions for you.
