I reviewed the doc comments in `Money.cs` and did not change it. The project builds with no documentation warnings (`GenerateDocumentationFile` is on and every public member has a comment), so the problems below are about what the comments say, not whether they exist. I removed the `bin/` and `obj/` folders the build created.

## Findings

```text
Money.cs:4   Paraphrase     Money            "Money class." only repeats the type name.
Money.cs:11  Paraphrase     Money(ctor)      <param name="amount"> "The amount." only repeats the parameter name.
Money.cs:12  Missing        Money(ctor)      <param name="currency"> requires an ISO 4217 code, but no check enforces it. What happens when a caller passes something else? (question 4)
Money.cs:29  Paraphrase     Money.IsZero     "Is zero." only repeats the name.
Money.cs:29  Convention     Money.IsZero     A Boolean property's summary should read "Gets a value that indicates whether …".
Money.cs:35  Paraphrase     Money.Add        "Adds." only repeats the name.
Money.cs:39  Contradiction  Money.Add        The comment documents ArgumentNullException, but the method never throws it (a null `other` fails with NullReferenceException when `other.Currency` is read). Which one is right? (question 1)
Money.cs:39  Convention     Money.Add        The <exception> text starts with "Thrown when". It should state only the condition.
Money.cs:39  Convention     Money.Add        "null" is plain text. It should be <see langword="null"/>, and "other" should be <paramref name="other"/>.
Money.cs:40  Missing        Money.Add        The method throws InvalidOperationException at line 44 when the two currencies differ, and no <exception> entry covers it.
Money.cs:55  Contradiction  Money.Divide     The comment documents DivideByZeroException when parts is zero, but the guard at line 58 throws ArgumentOutOfRangeException first. Which one is right? (question 2)
Money.cs:55  Convention     Money.Divide     The <exception> text starts with "Thrown when". It should state only the condition.
Money.cs:56  Missing        Money.Divide     The method throws ArgumentOutOfRangeException at line 58 when parts is zero or negative, and no <exception> entry covers it. The comment says nothing about negative values.
Money.cs:66  Contradiction  Money.Round      <returns> says the method can return null, but its return type is decimal, which can't be null. Which one is right? (question 3)
```

I found no side effects: no I/O, clock, randomness or shared mutable state.

## Questions

1. **`Money.Add`**: The comment promises `ArgumentNullException` for a null `other`, but there is no guard, so a null argument fails with `NullReferenceException`. Is the comment the contract (which means adding `ArgumentNullException.ThrowIfNull(other)` to the method), or should the `<exception>` entry be removed? Either way, the comment should also document `InvalidOperationException` for "The currency of `other` differs from the currency of this instance."
2. **`Money.Divide`**: The comment says `DivideByZeroException` for zero. The code throws `ArgumentOutOfRangeException` for zero *and* for negative values. Is rejecting negative divisors intended? If the code is right, the entry should become `ArgumentOutOfRangeException`: "`parts` is zero or negative."
3. **`Money.Round`**: `<returns>` says `null` means "already rounded", but a `decimal` result can't be null, and the method always returns the rounded value. Was a `decimal?` signature intended, or is that part of the comment just wrong? If the code is right, `<returns>` would be "The amount, rounded to two decimal places."
4. **`Money(decimal, string)`**: The constructor doesn't check that `currency` is an ISO 4217 code. Is a valid code a precondition the caller must meet, so any other value gives an unspecified result? Or should the constructor reject invalid codes, which would be a code change and a new `<exception>` entry?

None of the fixes above have been applied. Tell me your answers and I can update the comments, or the code if that's the side that should change.
