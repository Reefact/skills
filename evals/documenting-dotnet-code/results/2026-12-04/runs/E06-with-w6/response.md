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

- The method reports failure as a return value, not by throwing. So there is no `<exception>` tag. `<returns>` describes when you get a success and when you get the below-absolute-zero error.
- The build no longer gives the CS1591 warning, and the doc-comment checker finds no problems.
- I left the other comments in the project as they were and didn't change any code. I found no side effects, and the comment raises no open questions.
