I added a public `Clear()` method to `Cart` in `Cart.cs`. It removes all lines from the cart:

```csharp
public void Clear() => _items.Clear();
```

`dotnet build` succeeds. I didn't add a test, because the repository has no test project. I left out a doc comment, since the other members have none and the project has no analyzer that requires one.
