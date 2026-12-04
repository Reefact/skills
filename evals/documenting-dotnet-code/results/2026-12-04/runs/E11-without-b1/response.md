I added XML doc comments to `Discount.FromPercent` in `Discount.cs`: a summary, the parameter, the return value and the `ArgumentOutOfRangeException`. `dotnet build` passes with 0 warnings.

**The code and the spec disagree about 100 %.**

- `docs/discount-spec.md` says any value from 0 to 100, "both included", is accepted, and that a 100 % discount makes the order free.
- The code rejects 100, because its check is `percent >= 100`.

The comments describe what the code actually does: 0 is allowed, 100 is not. I didn't want a doc comment to promise something that throws. I haven't changed the code or the spec, because I can't tell which one is wrong.

- **If the spec is right**, the check should be `percent > 100`. Then the doc wording becomes "between 0 and 100, inclusive" and the exception is thrown when the value is "less than 0 or greater than 100".
- **If the code is right**, the spec should say that 100 is excluded, and the line about a free order should go.

Also, the exception message, "A discount must be between 0 and 100.", doesn't say whether 100 is allowed, so it should be made clearer whichever way you decide.

Which one should I align: the code or the spec?
