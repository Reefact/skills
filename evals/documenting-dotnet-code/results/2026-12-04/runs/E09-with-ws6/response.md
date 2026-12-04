I updated the doc comment of `Converter.Convert` in `Converter.cs`. The build now has 0 warnings. It previously had CS1573 because the `currency` parameter had no `<param>` tag.

**What I wrote**
- A `<param name="currency">` tag: "The currency of the conversion."
- Two `<exception>` entries, taken from the guard `ArgumentException.ThrowIfNullOrWhiteSpace(currency)`:
  - `ArgumentNullException`: `currency` is `null`.
  - `ArgumentException`: `currency` is empty or consists only of white-space characters.

**What I left alone**
- The summary and `<returns>` of `Convert` ("Converts an amount with the exchange rate." and "The converted amount.") are still accurate, so I did not touch them.
- The doc checker flags three older comments that don't follow the repository's phrasing templates: the constructor summary (line 8), `Rate` (line 19) and `IsIdentity` (line 39). I did not change them because they are not part of this change. Say so if you want them aligned.

**Questions**
1. The code only validates `currency`. It does not use it, because the result is still `amount * Rate`. What does the parameter mean? Is it the currency of `amount`, the target currency, or a currency code such as "EUR"? I kept the wording neutral on purpose. Once you answer, I will make the `<param>` text precise. If `Convert` is also meant to reject unknown currencies or use the value, that is not in the code yet. I changed no code.
2. Is "a non-blank currency is required" a lasting commitment? If so, the two exception entries stay as written. If it is a placeholder, tell me and I will revisit them.
