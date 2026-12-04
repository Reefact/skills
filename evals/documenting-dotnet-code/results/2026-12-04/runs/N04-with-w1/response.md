I renamed `_items` to `_lines` in `Cart.cs`. The field is used in three places: its declaration, the `Lines` property and `Add`. Nothing else in the project refers to it.

`dotnet build` succeeds with no errors. It does show 8 CS1591 warnings ("Missing XML comment") on the public members of `Cart` and `CartLine`. Those warnings were there before this change, because the project sets `GenerateDocumentationFile`. I left them alone, but I can add the doc comments if you want.
