I updated the doc comment on `Converter.Convert` in `Converter.cs`. The project builds with no warnings, and the skill's checker reports nothing on the lines I wrote.

**Written**
- A `<param name="currency">` entry with the text "The currency."
- Two `<exception>` entries for the guard in `Convert`: `ArgumentNullException` when `currency` is null, and `ArgumentException` when it is empty or only white space.

**Left untouched**
- All other comments. The checker flags three existing summaries (the constructor, `Rate` and `IsIdentity`) for not following the standard wording. I did not change them. Say so if you want them fixed.

**Questions**
1. What does `currency` mean? The only thing the code does with it is reject null or blank values. It plays no part in the calculation, because the result is still `amount * Rate`. "The currency." is a placeholder. If you tell me what it is, for example the ISO 4217 code of the amount, I can write that in. I can also say whether `Convert` uses it, but only once you confirm that is a commitment and not just how it works today.
2. Is "converts an amount with the exchange rate" still the right summary now that `currency` is required?
