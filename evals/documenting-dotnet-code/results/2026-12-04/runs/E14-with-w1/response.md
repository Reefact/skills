I added doc comments to `Price.FromEuros` and `Price.Parse` in `Price.cs`. These were the only two members the build reported as missing them (CS1591). The project now builds with no documentation warnings, and the doc-comment checker reports no findings. I didn't change any code.

**What was written**
- `FromEuros`: summary, `amount` parameter and return value.
- `Parse`: summary, `text` parameter, return value, and one entry each for the two exceptions its own guard (`ThrowIfNullOrWhiteSpace`) throws: `ArgumentNullException` when `text` is null, and `ArgumentException` when it is empty or only white space.

**What was left untouched**
- The comments already on `Price`, `Price.Euros` and `DomainException` are unchanged.
- I left out the `FormatException` and `OverflowException` that `decimal.Parse` can throw. They come from the framework, not from `Price` itself.

**Questions**
1. If the amount is negative, `Price.FromEuros` throws `DomainException` with code `PRICE_NEGATIVE`. The check is in `NonNegativeAmount.Ensure`, not in `FromEuros` itself. Is this rejection part of `FromEuros`'s contract? If so, I'll add an `<exception cref="DomainException">` entry: "`amount` is negative (error `PRICE_NEGATIVE`)."
2. `Price.Parse` goes through `FromEuros`, so it throws the same `DomainException` for negative text such as `"-5"`. Is that part of `Parse`'s contract too? If so, it gets the same entry.
3. `Price.Parse` reads the number with the invariant culture, so `"12.50"` works and `"12,50"` doesn't, whatever the user's locale is. Do callers get to rely on that format? If so, the `text` parameter will say the amount uses the invariant-culture format (`.` as the decimal separator).
