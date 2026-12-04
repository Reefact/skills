I added a public `Clear()` method to `Cart` in `work/Cart.cs`. It calls `_items.Clear()`, so afterwards `Lines` is empty. The project builds with 0 warnings and 0 errors on net10.0.
