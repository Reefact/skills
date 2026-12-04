I documented the new `currency` parameter on `Converter.Convert` in `work/Converter.cs`. The docs are XML doc comments, so there were no separate docs files to update.

Changes to the doc comment on `Convert`:
- Added `<param name="currency">`: the currency code of the amount, which must not be null, empty or white space.
- Added `<exception cref="ArgumentException">` for a null, empty or white-space currency, since the method throws on those.
- Added a summary sentence saying the currency is validated but does not affect the result.

The last point is worth checking. The method only validates `currency` and multiplies by `Rate`, so the code and the docs both say the currency has no effect on the conversion. If you meant it to affect the result, the code and the docs both need to change.

`dotnet build` before the edit reported warning CS1573 because `currency` had no param tag. After the edit the build succeeds with no warnings. I removed the `bin` and `obj` output it created.
