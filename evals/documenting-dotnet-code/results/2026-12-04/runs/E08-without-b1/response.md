I reviewed the doc comments in `Money.cs` and left the file unchanged. The project builds with no warnings, so every public member has a comment and every `cref` resolves. But three comments contradict the code, and several more say nothing a reader couldn't get from the member's name.

## Comments that contradict the code (fix first)

1. **`Add`, lines 34–39.** The comments promise one exception that never happens and leave out one that does.
   - `ArgumentNullException` is documented, but nothing throws it. If `other` is null, `other.Currency` throws a `NullReferenceException`. Either add `ArgumentNullException.ThrowIfNull(other);` or remove that `<exception>` tag.
   - The `InvalidOperationException` thrown when the currencies differ is not documented at all, and that's the exception callers actually need to know about.

2. **`Divide`, line 55.** The comment says `DivideByZeroException` "when parts is zero". The code throws `ArgumentOutOfRangeException` (from `ThrowIfNegativeOrZero`), and it also throws for negative values. Suggested replacement:
   `/// <exception cref="ArgumentOutOfRangeException"><paramref name="parts"/> is zero or negative.</exception>`

3. **`Round`, line 66.** The comment says the method returns `null` "if the amount is already rounded". It returns `decimal`, which can't be null, and it always returns the rounded value. Remove that clause.

## Comments that are vague or leave out behaviour callers depend on

4. **`Round`, more issues.**
   - The return type is a bare `decimal`, not a `Money`, so the currency is lost. The `<returns>` should say so, unless returning a bare `decimal` is itself a mistake.
   - "Rounds the amount" sounds like it changes the instance. It doesn't (the type is immutable), so "Returns the amount rounded to…" is clearer.
   - `Math.Round(decimal, int)` uses banker's rounding (`MidpointRounding.ToEven`): 2.345 becomes 2.34, not 2.35. In money code that surprises people and should be stated.
   - The precision is always 2, whatever the currency (JPY has 0 decimal places, BHD has 3). State that it's fixed.

5. **`Divide`, summary and `<returns>`.** "Splits the amount into equal parts" suggests you get all the parts back, but you get one share. Decimal division also doesn't round: 10 / 3 gives `3.3333333333333333333333333333`, and three of those don't add up to 10. Suggested wording: "Returns one share of the amount divided into `parts` equal parts. The result is not rounded, so the shares may not add up exactly to the original amount."

6. **`Add`, summary and params.** "Adds." says nothing. Suggested: "Returns the sum of this amount and `other`. Both must have the same currency." In the `<exception>` text, refer to `other` as `<paramref name="other"/>`, not plain "other".

7. **`IsZero`, line 30.** "Is zero." is not a sentence and doesn't follow .NET style for booleans. Suggested: "Gets a value indicating whether the amount is zero."

8. **Class summary, line 4.** "Money class." only repeats the name. Something like: "An immutable amount of money in a single currency. Operations that combine two values require matching currencies."

## Minor

9. **Constructor and `Currency`.** These say "ISO 4217 currency code", but the constructor doesn't check it: null, empty or `"xyz"` are all accepted. Either validate it, or say in the docs that the caller is responsible. `amount` ("The amount.") could also say whether negative values are allowed. Right now they are.

10. **`Amount`.** "Gets the amount." is fine, but it could say the value is in major units (for example 12.50 for twelve euros fifty), since that's the usual question about a decimal money field.

Points 1–3 are the important ones. Those comments are simply wrong, and the build can't catch them. Points 4–5 cover real behaviour (banker's rounding, lost currency, shares that don't add up) that the docs should tell callers about. The rest is wording. Two of these come down to a choice between changing the code and changing the comment: adding a null check in `Add`, and `Round` returning a `decimal`. I can do either once you decide.
