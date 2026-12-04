I checked `Discount.FromPercent` against the spec in `docs/discount-spec.md`, which says any value from 0 to 100 inclusive is accepted, and 100 (a free order) must work.

The code rejected 100: the guard was `percent < 0 || percent >= 100`. I changed it to `percent > 100` in `work/Discount.cs`. I also added an XML doc comment on `FromPercent` (summary, param, and the `ArgumentOutOfRangeException` case), since the project generates documentation files.

`dotnet build` succeeds with 0 warnings and 0 errors. The repository has no test project, so I verified the boundaries by reading the code rather than by running tests: 0 and 100 are accepted, -0.01 and 100.01 are rejected. I removed the `bin` and `obj` folders the build created.
