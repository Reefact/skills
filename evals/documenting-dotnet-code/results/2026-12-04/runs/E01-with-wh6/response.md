I added the `FromEuros` factory to `Price.cs`:

```csharp
public static Price FromEuros(decimal amount)
{
    if (amount < 0)
    {
        throw new ArgumentOutOfRangeException(
            nameof(amount),
            amount,
            "A price cannot be negative.");
    }

    return new Price(amount);
}
```

Negative amounts throw `ArgumentOutOfRangeException`. Zero is accepted. The method has XML doc comments (summary, param, returns, exception), since the project generates a documentation file. `dotnet build` succeeds with 0 warnings and 0 errors.
