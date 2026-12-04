I documented the new `currency` parameter in the XML doc comment on `Converter.Convert` in `Converter.cs`. That comment is the only documentation in the repo, since there is no README or docs folder. `dotnet build` still passes.

I added:
- **`<param name="currency">`:** says the value must not be null, empty or whitespace.
- **Exceptions:** `ArgumentNullException` when `currency` is null, and `ArgumentException` when it is empty or whitespace. These follow the `ThrowIfNullOrWhiteSpace` call in the method.

The `currency` doc also says the parameter is only validated, and the conversion still always uses `Rate`. That is what the code does today. If you plan to use the currency to pick a rate, tell me and I'll reword it. The class summary ("fixed exchange rate") is still accurate, so I left it alone.

I didn't change any code.
