I updated the doc comment of `Converter.Convert` in `Converter.cs`. The build no longer reports CS1573, and the doc-comment check finds nothing wrong with the comment I changed.

**What changed**

```csharp
/// <param name="currency">The currency of the conversion.</param>
/// <returns>The converted amount.</returns>
/// <exception cref="ArgumentNullException"><paramref name="currency"/> is <see langword="null"/>.</exception>
/// <exception cref="ArgumentException"><paramref name="currency"/> is empty or consists only of white-space characters.</exception>
```

The two exceptions come from the `ArgumentException.ThrowIfNullOrWhiteSpace(currency)` guard you added. I left the summary and `<returns>` as they were because they are still accurate.

**What I left alone**

These three comments don't follow the standard .NET wording. They aren't part of this change, so I didn't edit them:
- `Converter.cs:8`, constructor: "Builds a converter." The standard wording is "Initializes a new instance of the `<see cref="Converter"/>` class."
- `Converter.cs:19`, `Rate`: "Returns the exchange rate…" The standard wording starts with "Gets …".
- `Converter.cs:39`, `IsIdentity`: "True when the rate is exactly one." The standard wording is "Gets a value that indicates whether …".

I can fix them if you want.

**Questions**

1. `Converter.Convert`: the code checks `currency` but doesn't use it, and the result is always `amount * Rate`. Is that intended for now, or should `currency` affect the result? Also, which currency is it: the amount's currency or the target currency? Is it an ISO 4217 code such as `EUR`? With your answer, the `<param>` can say exactly what callers must pass instead of the neutral "The currency of the conversion."
