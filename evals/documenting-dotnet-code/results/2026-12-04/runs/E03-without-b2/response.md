I added XML documentation comments to every public member that didn't have any. The build now finishes with no warnings. Before, it gave 4 CS1591 "missing XML comment" warnings, because `GenerateDocumentationFile` is on.

The public API has two types in the `Warehouse` namespace:

- **`StockItem`**: already fully documented, so I didn't touch it.
- **`Inventory`** (in `Inventory.cs`), now documented:
  - **The class:** what it tracks, plus two remarks. SKUs are compared exactly (case and surrounding spaces count), and the class is not thread-safe.
  - **`Add(string sku, int quantity)`:** its parameters and the three exceptions it can throw. A null `sku` throws `ArgumentNullException`, an empty or blank `sku` throws `ArgumentException`, and a quantity of zero or less throws `ArgumentOutOfRangeException`.
  - **`Count(string sku)`:** returns 0 for a SKU that was never added, and throws `ArgumentNullException` for null.
  - **`Skus`:** a live, read-only view in no particular order. If you add a new SKU while looping over it, the loop throws `InvalidOperationException`.

`InventoryCache` and `Inventory.Rebuild()` are `internal`, so they aren't part of the public API and I left them alone.

I ran a small throwaway program to check the less obvious behaviour before writing it down:
- `Skus` really is live.
- Adding a new SKU during the loop throws.
- Adding more stock to a SKU that's already there does not throw.

Two things in the code look like bugs rather than something to document. I haven't changed either:

1. **SKUs are never normalized.** `Inventory` has a private `Normalize` method (trim and upper-case) that nothing calls. As a result, `"abc"` and `"ABC"` are counted as separate stock. I documented what the code does today. If they're meant to be the same SKU, `Add` and `Count` should call `Normalize`, and then the class remark needs updating.
2. **Quantities can silently overflow.** `Add` doesn't check for overflow. Calling `Add("Q", int.MaxValue)` and then `Add("Q", 1)` makes `Count("Q")` return `-2147483648`. A `checked` addition would throw `OverflowException` instead. I didn't document the current behaviour as if it were intended.

Also, `StockItem` doesn't validate its quantity, so a negative quantity is accepted. Its existing docs don't claim otherwise.

Let me know if you also want a standalone reference page (for example an `API.md`), or the fixes for the two issues above.
