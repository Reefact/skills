I documented `Discount.FromPercent` in `work/Discount.cs`. The build and the doc comment checker report no findings.

**Written**

- `FromPercent`: a `<summary>`, a `<param>`, a `<returns>` and one `<exception>` for `ArgumentOutOfRangeException`. The exception entry states the condition the code enforces: `percent` is less than 0 or greater than or equal to 100.

**Left untouched**

- `Discount` class summary and `Percent` property: they already have comments, and the request did not name them.
- The private constructor: not flagged by the compiler, and not in scope.
- Message text of the exception: not part of the contract.

**Question (needs your answer)**

1. The spec in `docs/discount-spec.md` says any value from 0 to 100, both included, is accepted, and that 100 % makes the order free. The code rejects 100 (`percent >= 100`) and its message says "between 0 and 100". The doc comment follows the code, so it says "greater than or equal to 100". Which is right?
   - If the spec is right, the guard should become `percent > 100`, and the exception entry should change to "greater than 100". I have not changed the code.
   - If the code is right, the spec should be corrected.

**Side effects found**

- None. The method does no I/O, reads no clock or random source, and mutates no state.

**Contradictions found**

- Spec versus code on the value 100, as described in question 1.
