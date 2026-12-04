namespace Warehouse;

/// <summary>
/// Represents a stock-keeping unit and its quantity at a given time.
/// </summary>
public sealed record StockItem
{
    /// <summary>
    /// Initializes a new instance of the <see cref="StockItem"/> class.
    /// </summary>
    /// <param name="sku">The stock-keeping unit.</param>
    /// <param name="quantity">The quantity in stock.</param>
    /// <exception cref="ArgumentException"><paramref name="sku"/> is empty or consists only of white-space characters.</exception>
    /// <exception cref="ArgumentNullException"><paramref name="sku"/> is <see langword="null"/>.</exception>
    public StockItem(string sku, int quantity)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(sku);
        Sku = sku;
        Quantity = quantity;
    }

    /// <summary>
    /// Gets the stock-keeping unit.
    /// </summary>
    public string Sku { get; }

    /// <summary>
    /// Gets the quantity in stock.
    /// </summary>
    public int Quantity { get; }
}
