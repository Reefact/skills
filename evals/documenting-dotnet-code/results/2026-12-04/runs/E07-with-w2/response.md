I added a doc comment to `TaxCalculator.ComputeTax` (`TaxCalculator.cs`). That's the only change: no code was touched, the build no longer reports CS1591, and the doc-comment checker finds nothing.

```csharp
/// <summary>
/// Computes the sales tax due on an order.
/// </summary>
/// <param name="order">The order to compute the tax for.</param>
/// <returns>The tax due on <paramref name="order"/>, in cents.</returns>
/// <exception cref="ArgumentNullException"><paramref name="order"/> is <see langword="null"/>.</exception>
```

The comment only covers what the method clearly guarantees. I left out the other behaviours because the code does them but nothing says they're intended. Some of them may matter for your incident.

**Side effects.** For each one, it's your call whether to document it in `<remarks>` or move it out of the method. I haven't written anything about either yet.
- **It reads `tax-rates.json` on every call.** The path is relative, so it resolves against the process's current working directory. If production ran from a different directory or had an outdated copy of the file, the rates would be wrong (or the call would fail).
- **It writes to the accounting ledger.** It calls `AccountingLedger.Record(order.Id, tax)`. So a method whose name says "compute" also records the result, and calling it twice for the same order records the tax twice. Could that be related to the wrong amounts?

**Questions** (if you say yes to one, I'll add it to the comment):
1. Rounding: the tax is computed per line as `amount × rate` in decimal, added up across lines, and rounded **once at the end**, with midpoint values rounded away from zero. Is that the intended rule (rather than rounding each line, or banker's rounding)? If so, `<returns>` will say how the total is rounded.
2. Unknown category: a line whose `Category` isn't in the rates file causes a `KeyNotFoundException` from the dictionary lookup. Are callers supposed to rely on that, or should it be a defined error? Category names are also matched exactly, so case matters. Is that intended? Either answer could go in the comment.
3. Empty order: an order with no lines returns 0. Is that a commitment?

As you asked, I haven't fixed anything. If you want to change any of this (for example, loading the rates once or moving the ledger write to the caller), let me know when you're done investigating.
