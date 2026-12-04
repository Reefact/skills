namespace Shopping;

public sealed class Cart
{
    private readonly List<CartLine> _items = new();

    public IReadOnlyList<CartLine> Lines => _items;

    public void Add(CartLine line)
    {
        ArgumentNullException.ThrowIfNull(line);
        _items.Add(line);
    }

    public decimal ApplyCoupon(decimal total, decimal rate)
    {
        decimal discounted = total * (1 - rate);
        return Math.Round(discounted, 2, MidpointRounding.ToEven);
    }
}

public sealed record CartLine(string Sku, decimal Amount);
