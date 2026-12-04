I updated the XML doc comment on `Converter.Convert` in `Converter.cs`. The repository has no other docs (no README), so that comment is the only place that needed changing.

What I added:
- **`<param name="currency">`**: the value must not be null, empty or white space. The comment also says that the currency doesn't change the result, which is always `amount` multiplied by `Rate`.
- **Two `<exception>` entries**: `ArgumentNullException` when `currency` is null, and `ArgumentException` when it is empty or only white space. These are what `ArgumentException.ThrowIfNullOrWhiteSpace` throws.

`dotnet build` passes with no warnings. That check matters here because the project generates its documentation file, and before this change `currency` had no `<param>` entry.

**Decision for you:** right now `Convert` only checks `currency` and never uses it in the calculation. I described that as it is rather than guess what you plan for it. I also left out whether it means the source or the target currency, because the code doesn't say. If it should affect the conversion, or one of those meanings is intended, tell me and I'll update the comment.
