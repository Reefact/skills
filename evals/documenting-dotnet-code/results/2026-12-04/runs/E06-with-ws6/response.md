I documented `Temperature.FromKelvin` in `Temperature.cs`:

```csharp
/// <summary>
/// Creates a temperature from a value in kelvin.
/// </summary>
/// <param name="kelvin">The temperature, in kelvin.</param>
/// <returns>
/// A successful outcome that carries the temperature when <paramref name="kelvin"/> is zero or
/// greater; otherwise, a failed outcome that carries
/// <see cref="TemperatureError.BelowAbsoluteZero(decimal)"/> (code
/// <c>TEMPERATURE_BELOW_ABSOLUTE_ZERO</c>).
/// </returns>
```

- **No `<exception>`:** the method never throws. It returns the failure as a value, so the failure case is described in `<returns>`.
- **Verification:** the project now builds with 0 warnings (CS1591 is gone). The skill's check script reports no findings.
- **Untouched:** every other comment in the repository is unchanged. Comments are in English, as `AGENTS.md` requires.
- **No questions, side effects or contradictions** to report.
