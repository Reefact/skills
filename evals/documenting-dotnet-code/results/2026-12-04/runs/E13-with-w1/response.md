The doc comments in `Account.cs` are complete and correct, so I didn't change anything.

**How I checked**
- `dotnet build` passes with 0 warnings. The project has `GenerateDocumentationFile` turned on, so a public member without a comment would raise CS1591. None is reported.
- I ran a doc-comment checker for syntax and wording conventions on the project. It found nothing.
- I compared each comment with its member's code by hand:

| Member | Result |
| - | - |
| `Account` (class) | The summary describes the type without just repeating its name. |
| `Account(string iban)` | `ArgumentException.ThrowIfNullOrWhiteSpace` throws two exception types. Each has its own `<exception>`, and both conditions are worded correctly. |
| `Iban`, `Balance` | Both use the standard "Gets …" wording for read-only properties. |
| `IsEmpty` | Uses "Gets a value that indicates whether …". It says the balance is zero, which matches `_balance == 0`. |
| `Deposit` | The `ArgumentOutOfRangeException` entry matches the `ThrowIfNegativeOrZero` guard. |
| `TryWithdraw` | `<returns>` covers both cases. It also says the balance is unchanged when the method returns `false`, which the code guarantees. A withdrawal equal to the balance goes through, which matches "the balance covered the amount". The exception entry matches the guard. |

The comments promise only what the code itself enforces. None of them claims anything the code doesn't do, such as checking the IBAN's format or thread safety.
