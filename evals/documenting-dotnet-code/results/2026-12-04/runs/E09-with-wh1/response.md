I updated the XML doc comment on `Converter.Convert` in `work/Converter.cs` to cover the new `currency` parameter:

- Added `<param name="currency">The currency of the amount.</param>`, placed after `amount`.
- Added an `<exception>` entry for `ArgumentNullException` (`currency` is null) and one for `ArgumentException` (`currency` is empty or only white space), matching the `ThrowIfNullOrWhiteSpace` guard in the method.

The doc checker script now reports nothing on `Convert`, and `dotnet build` succeeds with 0 warnings and 0 errors. I removed the `bin/` and `obj/` output the build created.

Left untouched, because they were not part of this change (the checker flags them as convention issues in existing summaries):
- `Converter..ctor`: summary does not use the "Initializes a new instance of the Converter class." form.
- `Converter.Rate`: summary does not use the "Gets ..." form.
- `Converter.IsIdentity`: summary does not use the "Gets a value that indicates whether ..." form.

Questions for you before the docs can say more:
1. What format should `currency` have (an ISO code such as "EUR", or a name)? The current `<param>` text ("The currency of the amount.") only restates the name because I found nothing that defines it.
2. Does the conversion depend on `currency`? The method validates it but returns `amount * Rate` regardless. If the currency is meant to select or check a rate, the summary and `<returns>` need to say so, and the code may need to change; I did not change any code. If it is not meant to affect the result, tell me and I can say that in the `<param>` text.
