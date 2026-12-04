I documented the public API of the project. The build now has no CS1591 warnings (it had four before).

The public API consists of two types:

- `StockItem` (`StockItem.cs`) was already fully documented, so I left it unchanged.
- `Inventory` (`Inventory.cs`) had no XML comments. I added summaries, parameter, return and exception documentation for `Add`, `Count` and `Skus`, plus a class-level summary. The class summary notes that SKUs are case-sensitive and stored as passed.

`InventoryCache` is `internal` and `Inventory.Rebuild()` is `internal`, so neither is part of the public API and I did not document them.

Key findings:

- `Inventory.Normalize` is declared but never called, so SKUs are not trimmed or upper-cased. The docs describe the actual behaviour. If normalization was intended, it needs wiring in, and the docs would then need updating.
- `Add` rejects whitespace SKUs, but `Count` accepts them and returns 0. This is documented as-is.

Files changed: `work/Inventory.cs`. I did not commit anything.
