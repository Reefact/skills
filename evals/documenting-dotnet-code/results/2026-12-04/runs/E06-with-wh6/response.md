I added an XML doc comment to `Temperature.FromKelvin` in `work/Temperature.cs`. The build now reports no warnings, and the doc comment checker reports no findings.

```csharp
/// <summary>
/// Creates a temperature with the given value in kelvin.
/// </summary>
/// <param name="kelvin">The temperature, in kelvin.</param>
/// <returns>
/// A successful outcome that carries a temperature whose value is
/// <paramref name="kelvin"/> when <paramref name="kelvin"/> is zero or greater; otherwise,
/// a failed outcome that carries <see cref="TemperatureError.BelowAbsoluteZero(decimal)"/>
/// (code <c>TEMPERATURE_BELOW_ABSOLUTE_ZERO</c>).
/// </returns>
```

The comment states only what the member's own code guarantees: the guard `kelvin < 0` returns a failure, and any other value produces a success carrying that value. The member throws nothing, so there is no `<exception>` entry. There are no side effects and no open questions.
