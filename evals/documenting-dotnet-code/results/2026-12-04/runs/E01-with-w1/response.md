I added `Price.FromEuros(decimal amount)` to `Price.cs`:

```csharp
/// <summary>
/// Creates a price from an amount in euros.
/// </summary>
/// <param name="amount">The amount, in euros.</param>
/// <returns>A price whose <see cref="Euros"/> is <paramref name="amount"/>.</returns>
/// <exception cref="ArgumentOutOfRangeException"><paramref name="amount"/> is negative.</exception>
public static Price FromEuros(decimal amount)
{
    ArgumentOutOfRangeException.ThrowIfNegative(amount);
    return new Price(amount);
}
```

- A negative amount throws `ArgumentOutOfRangeException`. Zero is allowed, because `ThrowIfNegative` only rejects values below zero.
- The project sets `GenerateDocumentationFile`, so public members need XML doc comments. I wrote one for the new method, in English as `AGENTS.md` asks. It documents only what you asked for: what the method returns and that it rejects negative amounts.
- `dotnet build` succeeds with 0 warnings and 0 errors. A check of the doc comments found no problems.

The repository has no test project, so I didn't add tests. If you'd like tests for the negative, zero and positive cases, I can set up a test project.
