I documented the public API with XML doc comments in English, matching the style already used in `StockItem.cs` and following `AGENTS.md`. The project builds with no warnings.

The public surface is two types, and only one needed work.

- **`StockItem`** already had full documentation, so I left it alone.
- **`Inventory`** had none, so I added it in `Inventory.cs`:
  - A type summary, with remarks that SKUs are case-sensitive and not trimmed, and that the type is not thread-safe.
  - `Add`: a summary, the parameters, and the exceptions. `ArgumentNullException` is thrown for a null SKU, `ArgumentException` for an empty or white-space SKU, and `ArgumentOutOfRangeException` for a quantity of zero or less.
  - `Count`: a summary, the parameter, and a return value of 0 for an unknown SKU. It throws `ArgumentNullException` for a null SKU.
  - `Skus`: a summary, plus a note that it is a live view in no guaranteed order, so you shouldn't call `Add` while enumerating it.

I left `InventoryCache`, `Rebuild` and `Normalize` undocumented because they are internal or private.

- **Unused `Normalize`:** `Normalize` (trim and uppercase) exists but nothing calls it. That is why I documented SKUs as case-sensitive and untrimmed. If you meant to normalize SKUs, the code and these docs will both need to change.
- **Unconfirmed overflow:** I didn't confirm what happens if a SKU's total quantity exceeds `int.MaxValue`, so the docs don't mention it.
