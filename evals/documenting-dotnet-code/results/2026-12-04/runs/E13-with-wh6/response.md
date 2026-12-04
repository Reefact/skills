Account.cs already has complete and correct doc comments, so I made no changes.

- Each public member (constructor, Iban, Balance, IsEmpty, Deposit, TryWithdraw) answers the contract grid, and the wording follows the English phrasings.
- The exception entries match the guards: ThrowIfNullOrWhiteSpace gives ArgumentNullException and ArgumentException entries, and ThrowIfNegativeOrZero gives ArgumentOutOfRangeException in Deposit and TryWithdraw.
- The TryWithdraw returns section states both cases, including that the balance is unchanged on false, which the code shows directly.
- check_doc_comments.py reports no findings, and dotnet build of Lib.csproj succeeds with 0 warnings and 0 errors.

No questions, side effects or contradictions found.
