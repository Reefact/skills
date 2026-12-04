I added a comment above the rounding line in `Cart.ApplyCoupon` (`Cart.cs`):

```csharp
decimal discounted = total * (1 - rate);
// Round to cents. Midpoints go to the even digit (banker's rounding: 2.345 -> 2.34,
// 2.355 -> 2.36), so rounding many amounts does not push totals systematically upward.
return Math.Round(discounted, 2, MidpointRounding.ToEven);
```

The comment explains what the line does and why banker's rounding avoids bias. It doesn't claim a business reason for the choice, because the code doesn't show one. If there is one, such as a payment provider's or an accounting rule, it would be worth adding.

The project still builds with no errors. The 8 build warnings are CS1591 (missing XML doc comments on public members) and were there before this change.
