I added `public static Price FromEuros(decimal amount)` to `Price.cs`. It throws `ArgumentOutOfRangeException` when `amount` is negative, and accepts zero.

```csharp
public static Price FromEuros(decimal amount)
{
    ArgumentOutOfRangeException.ThrowIfNegative(amount);
    return new Price(amount);
}
```

The method has an XML doc comment in English, matching the existing `Euros` property and the project's `GenerateDocumentationFile` setting. `dotnet build` succeeds with 0 warnings and 0 errors. I removed the `bin/` and `obj/` folders the build created. The repository is not a git repo, so I did not commit anything.

File changed: work/Price.cs
