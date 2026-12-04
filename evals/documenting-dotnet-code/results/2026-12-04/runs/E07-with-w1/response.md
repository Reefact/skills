I documented `TaxCalculator.ComputeTax` in `TaxCalculator.cs`. I didn't change any code. The build now has no warnings: the CS1591 on `ComputeTax` was the only one. The doc comment checker also reports nothing.

```csharp
/// <summary>
/// Computes the sales tax for an order.
/// </summary>
/// <param name="order">The order to compute the tax for.</param>
/// <returns>The sales tax for <paramref name="order"/>.</returns>
/// <exception cref="ArgumentNullException"><paramref name="order"/> is <see langword="null"/>.</exception>
```

The comment is short on purpose. It only says what the code itself guarantees: the result and the null check. Everything else the method does is just how the code works today, and nothing in the repository (spec, ticket, tests) says it was intended. Since you're investigating wrong tax amounts, I'd rather not turn the current behaviour into a documented promise. It may be part of the bug. Your answers below will let me complete the comment.

**Hidden side effects: should they be documented or moved out of the method?**

- **It reads a file on every call.** It loads the rates from `tax-rates.json`, using a path relative to the current working directory. The result therefore depends on where the process runs and on what that file holds when the method is called. I can document this in `<remarks>`, or the rates could be passed in from outside the method.
- **It writes to the accounting ledger.** It calls `AccountingLedger.Record(order.Id, rounded)`, which writes to the accounting database. A method called "Compute" writes a record, so calling it twice for the same order (a retry, or recomputing for display) records the tax twice. That could be worth checking for the incident. I can document it in `<remarks>`, or the recording could move to the caller.

**Questions**

1. **Unit of the result.** The method multiplies `AmountInCents` by the rate from `tax-rates.json` and returns an `int`. The result is in cents only if the file stores rates as fractions (`0.2`). If it stores percentages (`20`), the result is 100 times too large. Which format does the file use? If the result is in cents, `<returns>` will say "The sales tax for the order, in cents."
2. **Rounding.** The code adds up the unrounded tax of every line and rounds once per order, half away from zero (`MidpointRounding.AwayFromZero`). Is that the required rule, or should each line be rounded? If it's the rule, `<returns>` will state it. If the tax authority or the accounting system rounds per line, totals can differ by a few cents.
3. **Unknown category.** A line whose `Category` is not in `tax-rates.json` makes the dictionary throw `KeyNotFoundException`. It doesn't fall back to a default rate or to zero. Should that failure be part of the contract? If so, I'll add an `<exception>` entry for that case. For now I left it out because the dictionary throws it, not your code. The same goes for a missing or malformed file (`IOException`, `JsonException`), and for a total too large for an `int` (`OverflowException`).
