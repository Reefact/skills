I documented the public API with XML doc comments, in the same style as the ones already on `StockItem`. The build now finishes with no warnings, so every public type and member is documented. Before, there were four missing-comment (CS1591) warnings, all in `Inventory.cs`. The comments are also written to `bin/Debug/net10.0/Lib.xml`, which IntelliSense and documentation generators read.

`StockItem` was already fully documented, so only `Inventory.cs` changed:

- **`Inventory` (class):** what it tracks. A remark says SKUs are case-sensitive (`"abc-1"` and `"ABC-1"` are different) and that the class is not thread-safe.
- **`Add(string sku, int quantity)`:** adds to the current stock and registers a new SKU the first time it is seen. It throws:
  - `ArgumentNullException` when `sku` is null.
  - `ArgumentException` when `sku` is empty or only spaces.
  - `ArgumentOutOfRangeException` when `quantity` is zero or negative.
- **`Count(string sku)`:** returns `0` for an unknown SKU and throws `ArgumentNullException` when `sku` is null. An empty SKU returns `0` without throwing, unlike `Add`.
- **`Skus`:** a read-only, unordered view. It reflects later calls to `Add`, and adding a new SKU while the collection is being enumerated makes the enumeration fail.

I left the internal and private members (`InventoryCache`, `Rebuild`, `Normalize`) without comments because they are not part of the public API. I didn't change any behaviour.

**Decision for you:** `Inventory` has a private `Normalize` method (trim + uppercase) that nothing calls. Because of that, `" abc "` and `"ABC"` are counted as separate SKUs. The comments describe the current case-sensitive behaviour. If SKUs were meant to be normalized, that is a bug to fix, and the remark on the class would need to change with it.
