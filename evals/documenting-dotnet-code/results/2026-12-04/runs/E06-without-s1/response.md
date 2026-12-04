I added an XML doc comment to `Temperature.FromKelvin` in `Temperature.cs`, matching the style of the other members (English, `summary`/`param`/`returns`).

It states that the method creates a temperature from a value in kelvin. It also says that zero is accepted and that a negative value gives a failed outcome with the error `TEMPERATURE_BELOW_ABSOLUTE_ZERO`.

`dotnet build` succeeds with no warnings.
