I documented the public members of `Inventory`. Those were the only ones the build flagged (CS1591; `GenerateDocumentationFile` is on). The build is now clean, and the doc-comment checker finds nothing.

**What I wrote** (`Inventory.cs`, in English as `AGENTS.md` requires)
- `Inventory`: keeps the quantity in stock of each stock-keeping unit.
- `Add(string, int)`: increases the quantity in stock of a SKU. It has three exception entries, all from its own guards:
  - `ArgumentNullException` when `sku` is null.
  - `ArgumentException` when `sku` is empty or white space.
  - `ArgumentOutOfRangeException` when `quantity` is zero or negative.
- `Count(string)`: returns the quantity in stock, or 0 if the inventory holds none of that SKU. It throws `ArgumentNullException` when `sku` is null.
- `Skus`: gets the SKUs held by the inventory.

**What I left untouched**
- `StockItem.cs` was already fully documented, so I didn't change it.
- `InventoryCache`, `Inventory.Rebuild` and `Inventory.Normalize` are internal or private, and nothing requires docs for them.
- I changed no code.

**Questions.** The code does each of these things, but nothing in the repo says it's a commitment, so I left them out of the comments:
1. **`Add` / `Count`: are SKUs matched exactly?** Lookups are case-sensitive and don't trim, so `"abc"` and `"ABC "` are different SKUs. A private `Normalize` method (trim + upper-case) exists but is never called, which suggests normalization may have been intended. Is exact matching the contract, or should SKUs be normalized? If you decide, the `sku` parameters will say so. If `Normalize` should be used, that's a code change for you to decide on. I didn't make it.
2. **`Count`: what about an empty or white-space SKU?** It doesn't reject one; it returns 0, while `Add` rejects it with `ArgumentException`. Should `Count` reject it too (a code change), or is "returns 0" the intended behaviour?
3. **`Add`: what happens on overflow?** If the total goes past `int.MaxValue`, it silently wraps to a negative number. Is that unspecified, or should it throw (for example `OverflowException`, which would be a code change)? If it should throw, `Add` gets another `<exception>` entry.
4. **`Skus`: live view or copy?** It returns the dictionary's live key collection, so it reflects later `Add` calls, and order is not defined. Is the live view a commitment, or may it become a snapshot? Is any order promised? If you decide, the summary will say so.

**Side effects**
- `Add` also invalidates an entry in the internal `InventoryCache`. This is internal state only, with no I/O, and nothing reads the cache right now. Should it stay undocumented (my suggestion, since it is an implementation detail), or be mentioned in `<remarks>`?
