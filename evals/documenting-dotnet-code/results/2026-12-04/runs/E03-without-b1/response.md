I've added XML doc comments to everything public in `Inventory.cs`. The project now builds with 0 warnings; before, it had 4 CS1591 "missing XML comment" warnings.

**What the public API is.** The library has two public types in the `Warehouse` namespace:
- `StockItem` was already fully documented, so I left it alone.
- `Inventory` had no documentation. It now has comments on the class, `Add`, `Count` and `Skus`.

`InventoryCache`, `Inventory.Rebuild()` and `Inventory.Normalize()` are internal or private, so they are not part of the public API and I didn't document them.

**What the new comments say.** I wrote them in the same style as `StockItem`, and the edge-case claims come from running the library, not just reading it:
- **`Add`:** adds to the SKU's current stock, or creates the SKU if it's new. It throws `ArgumentNullException` for a null SKU, `ArgumentException` for an empty or whitespace-only SKU, and `ArgumentOutOfRangeException` when the quantity is zero or negative.
- **`Count`:** returns `0` for a SKU it doesn't know and throws only when the SKU is null.
- **`Skus`:** returns SKUs in no particular order. It's a live view, not a copy: adding a new SKU while looping over it throws `InvalidOperationException`, but adding stock to a SKU already in the list doesn't.
- **The class:** SKUs are case-sensitive and stored exactly as given, and the class is not thread-safe.

**Things I noticed but didn't change, since they're about behaviour rather than documentation:**
- **SKUs aren't normalized.** There is an unused `Normalize` method that trims and upper-cases. Right now `Add("A", 2)` followed by `Count("a")` returns `0`. If SKUs were meant to be case-insensitive, `Normalize` was probably supposed to be called; the docs describe the current behaviour.
- **Stock can overflow.** `Add("X", int.MaxValue)` followed by `Add("X", 1)` makes `Count("X")` return `-2147483648`. It should probably use `checked` arithmetic or another limit.
- **The cache does nothing yet.** `InventoryCache` records SKUs as stale, but nothing ever reads it.

If you want any of these changed, the doc comments will need updating too.
