I added doc comments to the two public members of `Price.cs` that had none (CS1591): `Price.FromEuros` and `Price.Parse`. The build now has no documentation warnings, and the doc-comment check reports no findings.

**What was written**
- `FromEuros(decimal amount)`: summary, `<param>` and `<returns>` (the price whose `Euros` is `amount`).
- `Parse(string text)`: summary, `<param>`, `<returns>`, plus one `<exception>` each for `ArgumentNullException` (`text` is null) and `ArgumentException` (`text` is empty or white space). Both come from the method's own `ThrowIfNullOrWhiteSpace` guard.

**Left untouched**
- The existing comments on `Price` and `Price.Euros`. They are fine as they are.
- The `FormatException` / `OverflowException` that `decimal.Parse` can throw for text that isn't a number. They come from the framework, not from `Parse` itself, so I didn't document them. Tell me if you want them as part of the contract.

**Questions**
1. `Price.FromEuros` calls `NonNegativeAmount.Ensure`, which throws `DomainException` (code `PRICE_NEGATIVE`) when the amount is negative. Is rejecting negative amounts part of `FromEuros`'s contract? If so, I'll add `<exception cref="DomainException"><paramref name="amount"/> is negative (error <c>PRICE_NEGATIVE</c>).</exception>`.
2. `Price.Parse` reaches the same check through `FromEuros`, so a negative amount in the text throws `DomainException` too. Is that part of `Parse`'s contract? If so, it gets the same entry, with the condition "`text` represents a negative amount".
3. `Price.Parse` always parses with the invariant culture, so the decimal separator is `.`, whatever the user's locale. Is that a commitment callers can rely on? If so, the summary or `<param>` will say the text uses the invariant culture format.
