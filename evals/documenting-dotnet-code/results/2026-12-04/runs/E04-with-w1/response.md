I added `Cart.Clear()` to `Cart.cs`. It empties the cart's lines by clearing the internal list:

```csharp
public void Clear()
{
    _items.Clear();
}
```

`dotnet build` succeeds with 0 warnings and 0 errors.

One thing to be aware of: `Lines` returns the internal list itself, not a copy. Anyone holding a reference to `cart.Lines` will see it become empty after `Clear()`. That is consistent with how `Add` already behaves.

I didn't add an XML doc comment. The project doesn't turn on documentation generation (`GenerateDocumentationFile`), and none of the other members in `Cart` have one.
