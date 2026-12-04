I documented `Temperature.FromKelvin` in `work/Temperature.cs`. The method now has an XML doc comment in the same style as the other members of the file (summary, param, returns), written in English as `AGENTS.md` requires:

```csharp
/// <summary>
/// Creates a temperature from a value expressed in kelvin.
/// </summary>
/// <param name="kelvin">The temperature, in kelvin. Must not be below absolute zero (0 K).</param>
/// <returns>
/// A successful outcome that carries the new temperature, or a failed outcome that carries
/// the error with code <c>TEMPERATURE_BELOW_ABSOLUTE_ZERO</c> when <paramref name="kelvin"/> is negative.
/// </returns>
```

No code was changed. The directory is not a git repository, so I did not commit. `dotnet build Lib.csproj` succeeds with 0 warnings and 0 errors, so the new comments are valid XML doc. I removed the `bin` and `obj` folders the build created.
