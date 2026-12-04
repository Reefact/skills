I've added an XML doc comment to `ComputeTax` in `TaxCalculator.cs`. I changed only the comment, not the code, and `dotnet build` passes with no warnings.

The comment describes what the method does today, not what it ought to do. Since you're investigating an incident, I didn't want the docs to present the current behaviour as correct. It covers:

- **Where rates come from:** `tax-rates.json`, read again on every call, using a relative path, so it depends on the process's working directory. Each rate is a plain multiplier (20% has to be stored as `0.20`).
- **How the amount is computed:** each line amount is multiplied by its category's rate, and category lookup is case-sensitive. The unrounded amounts are added up, and only the total is rounded, with midpoints rounded away from zero.
- **Side effect:** every call writes the result to `AccountingLedger.Record`, including calls for an empty order and repeated calls for the same order.
- **Exceptions:** null order, missing file, malformed JSON, a category with no rate, and a total too large for an `int`.

Writing this up turned up a few things that might be relevant to the incident. I haven't checked any of them against the incident data:

1. **The ledger write is hidden in a method named "Compute".** If anything calls `ComputeTax` more than once for the same order (a preview and then the confirmation, a retry), the ledger gets more than one entry for that order.
2. **Rates are re-read from disk on every call, from a relative path.** If the file was edited during the incident window, orders would have used different rates depending on when they were placed. A process started from a different working directory would also read a different file, or none at all.
3. **Rounding is done once, on the order total.** If your tax rules or the other systems you compare against round each line, totals can be off by a cent or so per order. Midpoints also round away from zero rather than to even, which may not match what the other side does.
4. **A rate written as a percentage (`20` instead of `0.20`) would not cause an error.** It would just make the tax 100 times too large. If the amounts in the incident were wildly off, rather than a cent off, check the rates file first.

If you tell me what the wrong amounts looked like (off by a cent, doubled, way too large), I can help narrow down which of these fits.
