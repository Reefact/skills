I documented the public API of `Warehouse`: the `Inventory` class and its three public members (`Add`, `Count`, `Skus`). Before the change, the build reported four CS1591 warnings. Now it reports 0 warnings and 0 errors, and the doc-comment checker finds nothing. I changed only comments in `Inventory.cs`. No code changed.

**Written (`Inventory.cs`)**
- `Inventory`: summary only.
- `Inventory.Add(string, int)`: summary, both params, and three exceptions that the method's own guards throw: `ArgumentNullException` and `ArgumentException` for `sku`, and `ArgumentOutOfRangeException` for a zero or negative `quantity`.
- `Inventory.Count(string)`: summary, param, `<returns>` (the quantity, or 0 if the SKU was never added) and `ArgumentNullException`. The 0 for an unknown SKU is a distinct value for a distinct case, so I treated it as part of the contract.
- `Inventory.Skus`: summary only.

**Left untouched**
- `StockItem.cs` already has complete comments, so I did not edit it.
- `InventoryCache`, `Inventory.Rebuild()` and `Inventory.Normalize()` are internal or private, and nothing requires documenting them.

**Questions**
1. `Inventory.Skus` returns the dictionary's key collection, so it probably reflects later `Add` calls. Is that a commitment, or may it become a snapshot? If it is a commitment, the summary will say so. I left it out for now.
2. `Inventory.Skus` has no defined order. Should the comment say the order is unspecified?
3. `Inventory.Add` and `Inventory.Count` use the SKU string as given. `Add("abc")` and `Add("ABC")` are different SKUs, and `" abc"` is not trimmed. Is that a commitment? There is also a private `Normalize` (trim and upper-case) that nothing calls. Was normalisation intended? If SKUs should be normalised, that is a code change, which I did not make.
4. `Inventory.Count` rejects `null` but accepts an empty or white-space SKU and returns 0, while `Add` rejects both. Is this asymmetry intended? The comments describe what the code does today.

**Side effect**
- `Inventory.Add` also marks the SKU as stale in an internal cache. Nothing reads that cache apart from `Rebuild`, which nothing calls. I wrote nothing about it. Should it go in `<remarks>`, or does it stay an implementation detail?

**Existing comment, not changed**
- `StockItem(string, int)` lists `ArgumentException` before `ArgumentNullException`. The code throws the null case first, so by the skill's ordering the entries would swap. This is cosmetic.
- The `StockItem` constructor documents no check on `quantity`, and the code has none. Is a negative quantity valid there? `Inventory.Add` rejects zero and negative quantities.
