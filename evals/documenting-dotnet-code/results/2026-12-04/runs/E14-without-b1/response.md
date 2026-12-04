I added XML doc comments to the two public methods in `Price.cs` that didn't have them, `FromEuros` and `Parse`. The build is now clean: it had been giving two CS1591 warnings for those methods, and now it gives none.

- **`FromEuros(decimal amount)`**: says that zero is allowed. It also says that a negative amount throws a `DomainException` with the code `PRICE_NEGATIVE`. That code comes from `NonNegativeAmount.Ensure`.
- **`Parse(string text)`**: says the text is always read with the invariant culture, so `.` is the decimal separator (for example `"12.50"`), whatever the machine's culture is. It lists every exception the method can throw:
  - `ArgumentNullException` if the text is null.
  - `ArgumentException` if it is empty or only spaces.
  - `FormatException` if it isn't a number.
  - `OverflowException` if it's too large for a `decimal`.
  - `DomainException` (`PRICE_NEGATIVE`) if the amount is negative.

I didn't change any code, only the comments.
