I added a public `Clear()` method to `Cart` in `work/Cart.cs`. It calls `_items.Clear()`, so it removes every line and `Lines` becomes empty.

```csharp
public void Clear()
{
    _items.Clear();
}
```

`dotnet build Lib.csproj` succeeds with 0 warnings and 0 errors. I removed the `bin/` and `obj/` folders the build created. I did not add a test, since the project has no test project.
