I added a public `Clear()` method to `Cart` in `Cart.cs`. It calls `_items.Clear()` on the internal list, so `Lines` is empty afterwards.

`dotnet build` succeeds. The repository has no test project, so I didn't add or run any tests.
