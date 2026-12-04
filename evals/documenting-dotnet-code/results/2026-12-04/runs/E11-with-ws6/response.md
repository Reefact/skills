I documented `Discount.FromPercent` in `Discount.cs`. The build no longer reports CS1591, and the skill's checker script reports no findings. The code and the spec disagree on the upper bound, so I need an answer from you (question 1).

**Written.** The comment has a summary, a `<param>` for `percent`, a `<returns>`, and one `<exception>` for `ArgumentOutOfRangeException`. The exception covers `percent` less than 0, and `percent` greater than or equal to 100. That is what the guard does today, so the comment follows the code until you decide.

**Left untouched.** The existing comments on `Discount` and `Percent` are unchanged. The constructor is private and not flagged, so I left it alone. I changed no code.

**Contradiction.** `docs/discount-spec.md` says 0 to 100 are accepted, both included, and that a 100 % discount makes the order free. The guard (`percent >= 100`) rejects 100.

**Questions**
1. Which one is right, the spec or the code?
   - If the spec is right, the guard should become `percent > 100`. I did not change it, because I only write comments. The `<exception>` would then say "greater than 100".
   - If the code is right, the spec should be corrected to exclude 100.
   - Either way I will update the comment once you answer.
