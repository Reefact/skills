I added a public `Clear()` method to `Cart` in `Cart.cs`. It removes all lines by calling `_items.Clear()`, so `Lines` is empty afterwards.

```csharp
public void Clear()
{
    _items.Clear();
}
```

It sits between `Add` and `ApplyCoupon`. `dotnet build` succeeds with no warnings or errors.

The repository is not a git repository, so I did not commit anything.
