I added `Price.FromEuros(decimal amount)` in `Price.cs`. It throws `ArgumentOutOfRangeException` for negative amounts, with the parameter name, the offending value and a message. Zero is allowed. Otherwise it returns a new `Price`. The XML doc comments are in English, per `AGENTS.md`.

`dotnet build` succeeds with no warnings. I didn't add tests because the repo has no test project.
