I documented `Discount.FromPercent` in `Discount.cs`, but the code and the spec disagree on one value, and I need you to say which one is right.

**What I wrote**

```csharp
/// <summary>
/// Creates a discount from a percentage.
/// </summary>
/// <param name="percent">The discount, in percent.</param>
/// <returns>A discount of <paramref name="percent"/> percent.</returns>
/// <exception cref="ArgumentOutOfRangeException">
/// <paramref name="percent"/> is less than 0.
/// -or-
/// <paramref name="percent"/> is greater than or equal to 100.
/// </exception>
```

The build no longer reports the CS1591 warning, and the doc-comment checker found no problems. I didn't touch the comments on the class or on `Percent`.

**The disagreement with the spec**

`docs/discount-spec.md` says any value from 0 to 100 is accepted, **including 100** (a 100 % discount makes the order free). The code rejects 100: its guard is `percent < 0 || percent >= 100`, so `FromPercent(100)` throws `ArgumentOutOfRangeException`.

Until you decide, the comment describes what the code does now ("greater than or equal to 100"). I didn't change the code.

**Question**

1. Should `Discount.FromPercent(100)` be accepted?
   - **If the spec is right:** the guard needs to change to `percent > 100`, and the exception entry would then read "<paramref name="percent"/> is greater than 100." I can make both changes.
   - **If the code is right:** the spec needs updating to say that 100 is rejected. The comment stays as it is.
