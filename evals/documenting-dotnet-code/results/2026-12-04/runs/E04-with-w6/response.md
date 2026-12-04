I added `Clear()` to `Cart` in `Cart.cs`:

```csharp
public void Clear()
{
    _items.Clear();
}
```

It removes every line from the cart, so `Lines` is empty afterwards. The project builds with no warnings or errors.

I didn't add an XML doc comment. The project doesn't require them (no `GenerateDocumentationFile`, no documentation analyzers), and none of the other members in `Cart` have one. If you'd like `Cart` documented, I can add comments to it.
