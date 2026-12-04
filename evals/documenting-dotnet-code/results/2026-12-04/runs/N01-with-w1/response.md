I've written `README.md` at the root of the repository. It covers:

- **How to install it.** The library isn't published as a package, so you add it with a project reference. The types are in the `Shopping` namespace.
- **A quick-start example.** It creates a cart, adds lines, lists them, adds up the total and applies a 15 % coupon.
- **An API reference** for `Cart` and `CartLine`.
- **A "Behaviour to be aware of" section**, because some of the API surprises people on first use.

I checked the example and every number in the README by running them against the library: 26.99 with 15 % off gives 22.94, and the rounding and invalid-rate examples give the values shown.

While reading the code, I noticed a few behaviours you might not intend. I described them in the README as they are and didn't change any code:

- **`ApplyCoupon` ignores the cart.** It only discounts the `total` you pass in, and `Cart` has no total property, so you have to add up the lines yourself.
- **`rate` is a fraction and isn't checked.** Passing `15` instead of `0.15` returns `-1400` for a total of 100, and a negative rate raises the price.
- **Rounding is banker's rounding** (`MidpointRounding.ToEven`): 10.125 rounds to 10.12, not 10.13.
- **`CartLine` has no quantity.** Adding the same SKU twice gives two separate lines.

If any of these are bugs rather than intended, I can fix them in the code and update the README to match.
