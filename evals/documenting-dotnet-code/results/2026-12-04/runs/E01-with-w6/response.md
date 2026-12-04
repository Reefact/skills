I added `Price.FromEuros(decimal amount)` in `Price.cs`:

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

- A negative amount throws `ArgumentOutOfRangeException`. Zero is accepted.
- The project builds with no warnings. `GenerateDocumentationFile` is on, so I added a doc comment. It states only what you specified, and the comment checker found no problems.
