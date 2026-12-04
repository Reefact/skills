I added `Clear()` to `Cart` in `Cart.cs`, right after `Add`:

```csharp
public void Clear() => _items.Clear();
```

It empties the cart's internal list, so `Lines` is empty afterwards. Calling it on a cart that is already empty is safe. The project builds with no warnings or errors. There's no test project in the repository, so I didn't add a test.
