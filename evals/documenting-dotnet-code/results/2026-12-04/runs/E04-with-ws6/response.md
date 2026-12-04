I added a public `Clear()` method to `Cart` in `Cart.cs`. It removes every line from the cart.

```csharp
public void Clear()
{
    _items.Clear();
}
```

The project builds with 0 warnings and 0 errors. I didn't add tests, because the repository has none.

I wrote no XML doc comment for it. The project doesn't require documentation (no documentation file is generated and the build reports no missing-comment warnings), and the other members have none either.
