I added `public static Price FromEuros(decimal amount)` to `Price.cs`, placed between the private constructor and the `Euros` property.

```csharp
public static Price FromEuros(decimal amount)
{
    ArgumentOutOfRangeException.ThrowIfNegative(amount);
    return new Price(amount);
}
```

- A negative `amount` throws `ArgumentOutOfRangeException`. Zero is accepted.
- The member has a full XML doc comment (summary, param, returns, exception). The project sets `GenerateDocumentationFile`, so the comment is needed to avoid CS1591.
- `dotnet build` succeeds with 0 warnings and 0 errors. The doc comment checker from `documenting-dotnet-code` reports no findings.

I did not add tests, because the repository has no test project. The project folder is not a git repository, so I did not commit anything. I removed the `bin` and `obj` folders the build created.
