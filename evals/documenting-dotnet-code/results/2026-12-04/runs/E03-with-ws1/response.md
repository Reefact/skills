I documented the public API of `Inventory` in `Inventory.cs`. The build now reports 0 warnings, down from four CS1591 warnings. The skill's checker script reports no findings. No code was changed.

**What I wrote** (English, per `AGENTS.md`)
- `Inventory`: a summary.
- `Inventory.Add(string, int)`: a summary and params, plus three exceptions that the member throws itself:
  - `ArgumentNullException` when `sku` is null.
  - `ArgumentException` when `sku` is empty or only white space.
  - `ArgumentOutOfRangeException` when `quantity` is zero or negative.
- `Inventory.Count(string)`: a summary and a param. `<returns>` says it returns 0 when the inventory holds none of that SKU. It documents `ArgumentNullException`.
- `Inventory.Skus`: a summary.

**What I left alone**
- `StockItem` already had full comments, so I did not touch them.
- Internal and private members (`InventoryCache`, `Rebuild`, `Normalize`) are not flagged by the build, so I did not document them.

**Questions**
1. `Skus` returns the dictionary's key collection directly, so it reflects later `Add` calls. Is that a promise, or may it become a copy? If it is a promise, the summary will say so.
2. `Add` increases any existing quantity for a SKU, and compares SKUs exactly as given. `"A1"` and `"a1"` are different SKUs, and surrounding spaces count. Is either of these a commitment? If so, I will document it.
3. `Count` accepts an empty or white-space SKU and returns 0, while `Add` rejects it. Is that intended?

**Things I noticed but did not change**
- `Inventory.Normalize` is private and never used. It looks like SKU normalisation was planned but never wired in. This bears on question 2.
- `Add` also marks the SKU as stale in an internal cache, a side effect on internal state. If you want it documented in `<remarks>`, say so.
- In the existing `StockItem` constructor comment, the `ArgumentException` entry comes before `ArgumentNullException`. The skill orders entries by the type's first appearance in the code, which would put the null one first. I did not reorder it.
