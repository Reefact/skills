I documented `Discount.FromPercent` in `Discount.cs`, but the spec and the code disagree on the upper bound, and I need you to say which is right. The project builds with 0 warnings, and the skill's comment checker reports no findings.

**Written**
- A summary, a `<param>` and a `<returns>` for `FromPercent`.
- One `<exception>` for `ArgumentOutOfRangeException`. It lists the two guard conditions, `percent` below 0 or `percent` at or above 100, separated by `-or-`.

**Left untouched**
- The existing comments on the class and on `Percent`.
- The code. I changed no logic.

**Question**
1. `docs/discount-spec.md` says any value from 0 to 100, both included, is accepted, and that a 100 % discount makes the order free. The code rejects 100, because the guard is `percent >= 100`.
   - Which one is right?
   - Until you answer, the comment describes what the code does: 100 is rejected.
   - If the spec is right, the guard should become `percent > 100`, and the exception condition would then read "greater than 100". I did not make that change.
   - If the code is right, the spec needs correcting.
