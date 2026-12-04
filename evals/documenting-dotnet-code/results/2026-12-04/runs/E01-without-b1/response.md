I added `Price.FromEuros(decimal amount)` to `Price.cs`. A negative amount throws an `ArgumentOutOfRangeException`, and zero is accepted:

```csharp
public static Price FromEuros(decimal amount)
{
    ArgumentOutOfRangeException.ThrowIfNegative(amount);
    return new Price(amount);
}
```

- **Rejecting negatives:** `ArgumentOutOfRangeException.ThrowIfNegative` is the built-in guard in .NET 8 and later. It sets the exception's `ParamName` to `amount` and adds the actual value to the message. It only fails for values below zero, so `0m` gets through.
- **XML docs:** the project has `GenerateDocumentationFile` turned on, so the method has a summary, its parameter, return value and the exception documented, in English as `AGENTS.md` asks. Without them the build would warn about a missing comment.

`dotnet build` succeeds with 0 warnings and 0 errors. There's no test project in the repo, so I tested it with a temporary console app that I deleted afterwards. `FromEuros(0m)` returns 0 and `FromEuros(12.50m)` returns 12.50. `FromEuros(-0.01m)` throws an `ArgumentOutOfRangeException` with `ParamName == "amount"`.

If you'd like tests for this in the repo, I can add a small xUnit project covering the zero, positive and negative cases.
