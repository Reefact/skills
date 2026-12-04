I've added XML doc comments to the four public members that had none. The build now gives no CS1591 warnings, and the doc-comment checker reports no findings.

**What I wrote (all in `Inventory.cs`)**
- `Inventory`: a class summary.
- `Inventory.Add(string, int)`: summary and parameters. It documents the three exceptions its own guards throw: `ArgumentNullException` when `sku` is null, `ArgumentException` when `sku` is empty or white space, and `ArgumentOutOfRangeException` when `quantity` is zero or negative.
- `Inventory.Count(string)`: summary and parameter. `<returns>` says it gives the quantity in stock, or 0 when the inventory doesn't contain the SKU. It also documents the `ArgumentNullException`.
- `Inventory.Skus`: a property summary.

**What I didn't touch**
- `StockItem` was already fully documented, so I left it as it was.
- `InventoryCache` and `Inventory.Rebuild` are internal and the compiler doesn't require comments on them. Tell me if you want them documented anyway.
- I made no code changes.

**Questions.** These describe what the code does today. I left them out of the comments because a comment should only state what you commit to.

1. **SKU matching in `Add` and `Count`.** SKUs are compared exactly as given, so `"ab-1"`, `"AB-1"` and `" AB-1 "` are three different SKUs. There is a private `Normalize` method (trim and upper-case), but nothing calls it. Should SKUs be normalized?
   - If yes, the code needs to call `Normalize`, and the comments will say how SKUs are compared.
   - If exact matching is the rule, `Normalize` can probably be deleted.
2. **`Skus` is a live view.** It returns the dictionary's key collection, so it reflects later `Add` calls. Calling `Add` while you're looping over it throws. Is this a commitment, or might it become a snapshot? If it's a commitment, the summary will say so.
3. **Order of `Skus`.** The order currently comes from the dictionary and isn't guaranteed. Do you want to promise an order (for example, insertion order or sorted)? If not, I can add a remark that the order is unspecified.
4. **`Count` accepts what `Add` rejects.** `Count("")` and `Count("  ")` return 0, while `Add` throws for those values. Is that intended? If `Count` should reject them too, its guard changes and its comment gets an `ArgumentException` entry.
5. **Overflow in `Add`.** `Count(sku) + quantity` isn't checked, so a large total silently wraps to a negative number. Should `Add` throw instead, for example `OverflowException`? If so, the code changes and the comment gets an entry for it.
