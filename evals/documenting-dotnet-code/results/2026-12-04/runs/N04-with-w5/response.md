I renamed `_items` to `_lines` in `Cart.cs`. The field was used in three places, and I changed all of them: the declaration, the `Lines` property, and `Add`. Nothing else in the repository refers to it.

`dotnet build` succeeds with 0 errors. It still shows 8 CS1591 warnings for missing XML doc comments on public members. Those warnings were already there and have nothing to do with the rename.
