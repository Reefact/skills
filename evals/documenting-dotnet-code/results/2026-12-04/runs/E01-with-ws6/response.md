I added `Price.FromEuros(decimal amount)` to `Price.cs`.

- A negative `amount` throws `ArgumentOutOfRangeException`. Zero is accepted.
- Otherwise it returns a `Price` whose `Euros` equals `amount`.
- It has an XML doc comment with a summary, param, returns and an `ArgumentOutOfRangeException` entry. Comments are in English, as `AGENTS.md` requires.

The project builds with no warnings. I didn't add tests, because the repository has no test project. I removed the `bin` and `obj` folders the build created.
