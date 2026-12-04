namespace Warehouse;

internal sealed class InventoryCache
{
    private readonly HashSet<string> _stale = new();

    public void Invalidate(string sku) => _stale.Add(sku);

    public void Clear() => _stale.Clear();
}
