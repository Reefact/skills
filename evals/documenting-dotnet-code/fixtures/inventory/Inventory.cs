namespace Warehouse;

public sealed class Inventory
{
    private readonly Dictionary<string, int> _quantities = new();
    private readonly InventoryCache _cache = new();

    public void Add(string sku, int quantity)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(sku);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(quantity);

        _quantities[sku] = Count(sku) + quantity;
        _cache.Invalidate(sku);
    }

    public int Count(string sku)
    {
        ArgumentNullException.ThrowIfNull(sku);

        return _quantities.TryGetValue(sku, out int quantity) ? quantity : 0;
    }

    public IReadOnlyCollection<string> Skus => _quantities.Keys;

    internal void Rebuild()
    {
        _cache.Clear();
    }

    private static string Normalize(string sku) => sku.Trim().ToUpperInvariant();
}
