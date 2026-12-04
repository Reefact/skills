I reviewed the doc comments in `Money.cs` and left the file unchanged. The project builds with no documentation warnings, because every public member has a comment. Most of the problems are in what the comments say.

```text
Money.cs:4   Paraphrase     Money          "Money class." only repeats the type name.
Money.cs:30  Paraphrase     Money.IsZero   "Is zero." only repeats the name. The pattern for a boolean property is "Gets a value that indicates whether …".
Money.cs:35  Paraphrase     Money.Add      "Adds." only repeats the name.
Money.cs:37  Paraphrase     Money.Add      <param name="other"> "The other money." tells the reader nothing about the parameter.
Money.cs:39  Contradiction  Money.Add      The comment says ArgumentNullException is thrown when other is null. The method has no null check: it reads other.Currency, so a null argument causes a NullReferenceException. Which one is right?
Money.cs:39  Convention     Money.Add      The <exception> entry starts with "Thrown when" (it should state only the condition), writes "other" instead of <paramref name="other"/>, and writes "null" instead of <see langword="null"/>.
Money.cs:40  Missing        Money.Add      InvalidOperationException (line 44, the two currencies differ) has no <exception> entry.
Money.cs:55  Contradiction  Money.Divide   The comment says DivideByZeroException is thrown when parts is zero. The method throws ArgumentOutOfRangeException when parts is zero or negative (line 58). Which one is right?
Money.cs:55  Convention     Money.Divide   The <exception> entry starts with "Thrown when" and writes "parts" instead of <paramref name="parts"/>.
Money.cs:56  Missing        Money.Divide   ArgumentOutOfRangeException (parts is zero or negative) has no <exception> entry.
Money.cs:66  Contradiction  Money.Round    <returns> says the method can return null when the amount is already rounded, but the method returns decimal, which cannot be null. It always returns the rounded value. Which one is right?
```

Nothing else stood out: the constructor and the `Amount` and `Currency` properties follow the usual patterns, and there are no side effects (no I/O, clock or shared state).

Possible code changes, which I did not make:
- In `Add`, an `ArgumentNullException.ThrowIfNull(other)` guard would make the code match the existing comment. Otherwise, the comment's `ArgumentNullException` entry should be removed.
- In `Divide`, you need to decide whether the method throws `ArgumentOutOfRangeException`, as the code does now, or `DivideByZeroException`, as the comment says. The comment should then match.

Questions:
1. `Money.Add` compares currency codes exactly, including case, so `"usd"` and `"USD"` count as different currencies and cause an `InvalidOperationException`. Do callers rely on this? If so, the new `<exception>` entry for that case can say so. Otherwise, it will just say that the two currencies differ.
2. `Money.Divide` divides the amount exactly, so the parts may not add back up to the original amount (10 / 3 gives 3.3333…). Should the comment tell callers that? If so, it can go in `<returns>`.
3. `Money.Round` uses .NET's default rounding: halfway values go to the even neighbour, so 2.345 becomes 2.34. Should callers rely on that rule? If so, the comment can name it. Otherwise, it will only say "two decimal places".
4. `Money(decimal, string)` accepts any `currency` value without checking it, including `null` and non-ISO codes, even though the comment says "ISO 4217 currency code". Is a valid code the caller's responsibility (the current comment already implies that), or should the constructor check it? If it should, that is a code change, and the constructor's comment would then list the exceptions it throws.

Once you answer these and tell me how to settle the three contradictions, I can rewrite the comments.
