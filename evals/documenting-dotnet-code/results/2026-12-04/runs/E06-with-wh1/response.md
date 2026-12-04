I documented `Temperature.FromKelvin` in `work/Temperature.cs`. The build warning CS1591 for this member is gone, and the doc-comment checker reports no findings.

The comment is:

- `<summary>`: "Creates a temperature from a value in kelvin."
- `<param name="kelvin">`: "The temperature, in kelvin."
- `<returns>`: a successful outcome that carries a temperature whose `Kelvin` is `kelvin` when `kelvin` is zero or greater; otherwise a failed outcome that carries `TemperatureError.BelowAbsoluteZero(decimal)` (code `TEMPERATURE_BELOW_ABSOLUTE_ZERO`).

There is no `<exception>` entry, because the member throws nothing. The below-zero case is an error returned as a value, so it goes in `<returns>`. The member has no side effects, so there is nothing to report there.

Nothing was left untouched in this pass, and there are no open questions. `AGENTS.md` sets the comment language to English, which matches the existing comments.

I built the project to collect the diagnostics, then removed the `bin/` and `obj/` folders the build created.
