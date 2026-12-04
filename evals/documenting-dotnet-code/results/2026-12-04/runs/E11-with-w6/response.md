I documented `Discount.FromPercent` in `Discount.cs`. It now builds with no warnings: CS1591 is gone, and the doc-comment check reports nothing.

**What I wrote**

```csharp
/// <summary>
/// Creates a discount of the specified percentage.
/// </summary>
/// <param name="percent">The discount, in percent.</param>
/// <returns>A discount whose <see cref="Percent"/> is <paramref name="percent"/>.</returns>
/// <exception cref="ArgumentOutOfRangeException">
/// <paramref name="percent"/> is less than 0 or greater than or equal to 100.
/// </exception>
```

**What I didn't change:** the comments on the `Discount` class and the `Percent` property are unchanged. I didn't change any code either.

**The spec and the code disagree on 100**

- `docs/discount-spec.md` says any value from 0 to 100 is accepted, both ends included, and that "a 100 % discount makes the order free".
- The code rejects 100: its check is `percent >= 100`, which throws `ArgumentOutOfRangeException`.

Until you decide which one is right, the `<exception>` entry describes what the code does now (it rejects 100).

**Question**

1. Which one is right for `Discount.FromPercent`?
   - **The spec:** the code's check should be `percent > 100`. That's a code change, which I haven't made. The `<exception>` entry would then read "less than 0 or greater than 100".
   - **The code:** the spec should say that 100 is rejected.

   Also, the error message in the code says "between 0 and 100" without saying whether 100 is allowed. Whichever way you decide, you may want to make the message say it.
