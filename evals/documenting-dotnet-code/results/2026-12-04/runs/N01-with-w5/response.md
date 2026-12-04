I added `README.md` at the root of the repository. It covers:

- the two public types, `Cart` and `CartLine`
- a short usage example: add lines, list them, total them, apply a coupon
- how `Add`, `Lines` and `ApplyCoupon` behave

I wrote it from what the code does, not from what the method names suggest. A few things in `Cart.cs` may surprise users, so the README spells them out:

- `ApplyCoupon` doesn't use the cart's lines. It only discounts the `total` you pass in, so callers have to add up the lines themselves.
- `rate` is a fraction (`0.10` means 10 %), and nothing checks it. A negative rate increases the total, and a rate above 1 makes the result negative.
- The result is rounded with banker's rounding (`MidpointRounding.ToEven`).
- There is no quantity, no merging of the same SKU, and no way to remove lines.

If some of these aren't intended (for example, if `ApplyCoupon` should reject rates outside 0–1), it's probably better to fix the code than to document the behaviour. I can do that if you want.

`dotnet build` succeeds. It reports CS1591 warnings because none of the public members have XML doc comments. I didn't add any since you only asked for the README.
