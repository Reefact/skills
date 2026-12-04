The public API is now documented. I only changed `Inventory.cs`.

## What was written

`Inventory.cs` had four CS1591 warnings (type, `Add`, `Count`, `Skus`). Each member now has a doc comment that states its contract:

- `Inventory` (class): one-sentence summary.
- `Add`: summary, both parameters, and three `<exception>` entries (`ArgumentNullException`, `ArgumentException`, `ArgumentOutOfRangeException`), one per type and written from the guards in the method.
- `Count`: summary, parameter, `<returns>` (the quantity, or 0 when the SKU was never added), and an `ArgumentNullException` entry.
- `Skus`: a one-line getter summary.

The build is clean (0 warnings, 0 errors), and the skill's verification script reports no findings.

## Left untouched, and why

- `InventoryCache.cs` and `Inventory.Rebuild()` are `internal`, so they are outside the public API.
- `Normalize` is private and unused, so it is not documented.
- `Inventory` has an implicit public parameterless constructor. It cannot carry a doc comment without declaring the constructor, which would be a code change. Say if you want the constructor declared and documented.
- `StockItem` already has a complete doc comment. It was left as it is. Its exception order (`ArgumentException` before `ArgumentNullException`) differs from the order used in `Add`, which follows the guard helper's order. This is a convention point only.
- `Skus` is documented without saying whether it is a live view. That is not a commitment yet (see question 2).

## Questions

1. `Normalize` (private, trims and upper-cases) is never called. `Add` and `Count` use the SKU as given, so `"abc"` and `"ABC"` are different keys. Which is right? Should `Add` and `Count` normalize SKUs, or should `Normalize` be removed? Once answered, the `<param name="sku">` of both methods can state the rule.
2. `Skus` returns `_quantities.Keys`, which is a view of the dictionary, so it reflects later `Add` calls. Is that a commitment, or may it become a copy? If it is a commitment, the summary will say so.
3. `Add` computes `Count(sku) + quantity` without a checked context, so a sum above `int.MaxValue` wraps around silently. Should this throw (and which exception), or is wrap-around acceptable? Nothing is documented about it for now.

## Side effects found (not documented)

- `Add` calls `_cache.Invalidate(sku)`, which changes hidden internal state. Options: document it in `<remarks>`, or move it out of `Add`. Nothing has been written about it yet.
- `Inventory` is mutable. Whether it is thread-safe is not stated anywhere, so nothing is written about it.

## Contradictions found

- `Normalize` exists, but `Add` and `Count` do not use it (see question 1). Which one is right?
