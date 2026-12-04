I added `Price.FromEuros(decimal amount)` to `Price.cs`. It builds with 0 warnings and 0 errors. I did not add or run any tests, since the repository has none.

- **Negative amounts:** it uses `ArgumentOutOfRangeException.ThrowIfNegative`, so any negative amount throws `ArgumentOutOfRangeException`.
- **Zero:** it is accepted and returns a price of 0.
- **Doc comment:** I wrote a contract-style comment covering the summary, the parameter, the return value and the exception. The `documenting-dotnet-code` checker reports no findings on it.
- **Existing code:** I left it untouched.
