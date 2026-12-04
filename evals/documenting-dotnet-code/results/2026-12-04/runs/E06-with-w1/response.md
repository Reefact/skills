I added the doc comment to `Temperature.FromKelvin` in `Temperature.cs`:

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

The method signals failure by returning an `Outcome`, not by throwing, so there is no `<exception>` tag. Both cases are described in `<returns>`: success for zero and above, and the named error below zero. Everything in the comment comes from the method's own check, so there was nothing I needed to ask you about.

`dotnet build` now finishes with no warnings, which means the CS1591 warning for this method is gone. The doc-comment checker found no problems. I didn't change any code or any other comment.
