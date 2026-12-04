I documented `Discount.FromPercent` in `work/Discount.cs`.

**Written**

The member now has a `<summary>`, a `<param name="percent">`, a `<returns>`, and one `<exception cref="ArgumentOutOfRangeException">` entry. The exception entry lists the two guard conditions the method enforces: `percent` is negative, or `percent` is greater than or equal to 100. The build has no warnings, and the doc comment checker reports no findings.

**Left untouched**

The `Discount` class summary and the `Percent` property comment are unchanged. No code was changed.

**Question**

1. The spec (`docs/discount-spec.md`) says any value from 0 to 100, both included, is accepted, and that 100 makes the order free. The code's guard (`percent < 0 || percent >= 100`) rejects 100. The spec and the code disagree, so I documented what the code does. Which one is right? If the spec is right, the guard should become `percent > 100` and the exception entry should change to "greater than 100". I have not changed the code.

**Side effects**

None found. The method has no I/O, clock, or mutable state.

**Contradictions**

The spec's upper bound (100 accepted) conflicts with the code's guard (100 rejected). See question 1.
