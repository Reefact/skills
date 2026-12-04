I added a two-line comment above the rounding line in `Cart.ApplyCoupon` (`Cart.cs`):

```csharp
decimal discounted = total * (1 - rate);
// Round to cents using banker's rounding: exact halves go to the even digit
// (e.g. 2.345 -> 2.34, 2.355 -> 2.36), so ties don't consistently round up.
return Math.Round(discounted, 2, MidpointRounding.ToEven);
```

The comment says what the line does: it rounds to cents, and exact halves go to the even digit. It doesn't give a business reason for picking banker's rounding, because nothing in the code says why it was chosen. If there is a specific reason, such as matching a payment provider or an accounting rule, you could add it to the comment.

`dotnet build` still succeeds with 0 errors.
