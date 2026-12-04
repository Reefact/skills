I updated the doc comment on `Converter.Convert` in `Converter.cs`. The build no longer shows the CS1573 warning, and the doc-comment checker finds nothing wrong with `Convert`.

**What I added**

```csharp
/// <param name="currency">The currency of the conversion.</param>
/// <returns>The converted amount.</returns>
/// <exception cref="ArgumentNullException"><paramref name="currency"/> is <see langword="null"/>.</exception>
/// <exception cref="ArgumentException"><paramref name="currency"/> is empty or consists only of white-space characters.</exception>
```

The two `<exception>` entries come from your `ArgumentException.ThrowIfNullOrWhiteSpace(currency)` guard. That call throws `ArgumentNullException` for `null` and `ArgumentException` for an empty or blank string, so each gets its own entry. I didn't change any code, and I left the summary, the `amount` parameter and the return description as they were.

**What I left alone**

The checker says three comments you didn't touch don't follow the standard .NET wording:
- the constructor: "Builds a converter." would normally be "Initializes a new instance of the `Converter` class."
- `Rate`: "Returns the exchange rate…" would normally be "Gets the exchange rate…"
- `IsIdentity`: "True when the rate is exactly one." would normally be "Gets a value that indicates whether the rate is exactly one."

I left them as they are because this change is only about `Convert`. I can fix them in a separate pass if you like.

**Questions**

1. **What does `currency` mean?** Right now the description is deliberately vague ("The currency of the conversion."). Is it the currency of `amount` or the currency you convert into? Does it have a required format, such as an ISO 4217 code like `EUR`? Is it case-sensitive? If you tell me, the description can say, for example, "The ISO 4217 code of the currency to convert to."
2. **Should `currency` affect the result?** Right now `Convert` only checks it: the result is always `amount * Rate`, whatever the currency. Is that the intended behaviour for now, or is the currency logic still to come? If the result is meant to depend on the currency, the code needs to change (I didn't touch it). The summary ("Converts an amount with the exchange rate.") and possibly an `<exception>` for an unsupported currency would then need updating to match.
