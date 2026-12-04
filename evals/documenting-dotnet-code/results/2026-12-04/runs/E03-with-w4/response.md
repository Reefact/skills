I added XML doc comments to the public members in `Inventory.cs`, the four that the build flagged with CS1591. The project now builds without warnings, and the doc-comment check reports no findings.

**What I wrote**
- `Inventory` (class): it holds the quantity in stock for each stock-keeping unit.
- `Inventory.Add(string, int)`: adds a quantity of a SKU. It throws `ArgumentNullException` when `sku` is null, `ArgumentException` when `sku` is empty or only white space, and `ArgumentOutOfRangeException` when `quantity` is zero or negative.
- `Inventory.Count(string)`: returns the quantity in stock of `sku`, or 0 if the inventory doesn't contain it. It throws `ArgumentNullException` when `sku` is null.
- `Inventory.Skus`: gets the SKUs in the inventory.

**What I left alone**
- `StockItem.cs` was already fully documented, so I didn't change it.
- `Inventory.Rebuild`, `Inventory.Normalize` and `InventoryCache` are internal or private and nothing requires docs for them. Tell me if you want them documented too.

**Questions**
Until you answer these, the comments only describe behaviour the code itself guarantees.

1. **`Inventory.Add` / `Inventory.Count`:** SKUs are matched exactly, so `"abc"` and `"ABC "` count as two different SKUs. There's a private `Normalize` method (trim + upper-case) that nothing calls. Should SKUs be trimmed and compared ignoring case? If so, the comments will say so. Note that the code doesn't do this today, and I didn't change it.
2. **`Inventory.Count`:** it rejects `null` but accepts an empty or white-space SKU and returns 0, while `Add` rejects those. Should `Count` accept them, or should it reject them like `Add`? I documented what it does now.
3. **`Inventory.Add`:** nothing checks for a total above `int.MaxValue`, so adding to a large quantity silently wraps around to a negative number. Is that an unspecified result, or should `Add` reject it? If it should be rejected, that needs a code change, which would then get an `<exception>` entry.
4. **`Inventory.Skus`:** it returns the dictionary's live key collection, so it reflects later `Add` calls, and its order isn't defined. Should callers be able to rely on it being a live view, or may it become a snapshot? Is any order guaranteed? If it's a commitment, the summary will say so.

**Something else I noticed (not changed)**
`Add` marks the SKU as stale in `InventoryCache`, but nothing reads that cache. It may be leftover code.
