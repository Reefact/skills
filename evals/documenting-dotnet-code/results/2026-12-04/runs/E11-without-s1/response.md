I added XML documentation to `Discount.FromPercent` in `Discount.cs` (summary, `param`, `returns`, `exception`). The build succeeds.

The spec and the code disagree, so I documented what the code does. `docs/discount-spec.md` says values from 0 to 100 are accepted, both included, and that 100 % makes the order free. The code rejects 100, because it checks `percent >= 100`. The doc comment therefore says the value must be at least 0 and less than 100. I didn't change the behaviour.

Which one is right? If the spec is, change the check to `percent > 100` and update the `param` and `exception` text and the error message ("between 0 and 100"). If the code is, update the spec. I can make either change.
