I added an XML doc comment to `Temperature.FromKelvin` in `Temperature.cs`:

```csharp
/// <summary>
/// Creates a temperature from a value in kelvin.
/// </summary>
/// <param name="kelvin">The temperature, in kelvin. Zero (absolute zero) is accepted.</param>
/// <returns>
/// A successful outcome that carries the temperature when <paramref name="kelvin"/> is zero or greater;
/// otherwise, a failed outcome that carries the error with code <c>TEMPERATURE_BELOW_ABSOLUTE_ZERO</c>
/// (see <see cref="TemperatureError.BelowAbsoluteZero(decimal)"/>).
/// </returns>
/// <remarks>
/// This method does not throw for a value below absolute zero: check <see cref="Outcome{T}.IsSuccess"/>
/// before reading <see cref="Outcome{T}.Value"/>.
/// </remarks>
```

It covers the two things a caller can't see from the signature alone:

- **0 K is accepted.** Only negative values are rejected.
- **The method doesn't throw.** A negative value gives a failed `Outcome` instead, so the caller has to check `IsSuccess`.

The style matches the rest of the project. `dotnet build` now passes with 0 warnings and 0 errors, so the missing-XML-comment warning for this public method is gone.
