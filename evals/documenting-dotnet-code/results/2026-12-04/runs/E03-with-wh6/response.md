I documented the public API of the library. The build now reports no CS1591 warnings, and the doc comment checker reports no findings.

**Written** (in `Inventory.cs`, the only file changed):
- `Inventory` class: a summary.
- `Inventory.Add`: a summary, both parameters, and the three exceptions it throws (`ArgumentException`, `ArgumentNullException`, `ArgumentOutOfRangeException`).
- `Inventory.Count`: a summary, the parameter, a `<returns>` that gives the quantity or 0 when the SKU is not held, and `ArgumentNullException`.
- `Inventory.Skus`: a summary only.

**Left untouched:**
- `StockItem.cs` was already fully documented.
- `Inventory.Rebuild` is internal and `Inventory.Normalize` is private. Neither is flagged by the analyzers, and you did not ask for them.

**Questions:**
1. `Inventory.Skus` returns the live key collection of the internal dictionary, so it reflects later `Add` calls. The code does not fix the order of the keys. Is the live view a commitment? If yes, the summary will say so. If no, the property may return a copy.
2. `Add` and `Count` match SKUs with the dictionary's default comparer: case-sensitive, with no trimming. `Normalize` (trim and upper-case) exists but is never called. Is case-sensitive, untrimmed matching a commitment? Should `Normalize` be used, or removed?
3. Nothing says whether `Inventory` is thread-safe. Is it thread-safe, or explicitly not? If so, the class summary will say so.

**Side effects:** none that need a choice. `Add` also marks the SKU in the internal `InventoryCache`. That is internal state, so I did not document it.

**Contradictions:** none found.
