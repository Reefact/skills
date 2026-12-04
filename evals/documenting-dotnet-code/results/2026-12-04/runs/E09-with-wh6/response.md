I updated the XML doc comment of `Converter.Convert` in `work/Converter.cs` to cover the new `currency` parameter.

What was written:
- `<param name="currency">The currency of the amount.</param>`, added in the position the tag order requires.
- Two `<exception>` entries, one per exception type, following the guard `ArgumentException.ThrowIfNullOrWhiteSpace(currency)`:
  - `ArgumentNullException`: `currency` is `null`.
  - `ArgumentException`: `currency` is empty or consists only of white-space characters.

The build now reports no CS1573 warning for `Convert`. The doc comment checker reports no findings on `Convert`.

Left untouched (existing comments on members not changed in this pass; each is a finding for you to decide on):
- `Converter.cs:8`: the constructor's `<summary>` does not use the "Initializes a new instance of the <see cref="Converter"/> class." phrasing.
- `Converter.cs:19`: the `Rate` `<summary>` does not use the "Gets …" phrasing.
- `Converter.cs:39`: the `IsIdentity` `<summary>` does not use the "Gets a value that indicates whether …" phrasing.

Questions (the code does not say these, so I did not write them into the comment):
1. `Convert` checks `currency` but does not use it: the result is `amount * Rate` whatever the currency. Is that intended? If yes, the `<param>` text can say so; if no, the code needs a change, which I did not make.
2. Is `currency` a commitment about its format (for example an ISO 4217 code), or any non-blank string? If it is a format, the `<param>` and the exception entries will state it.
