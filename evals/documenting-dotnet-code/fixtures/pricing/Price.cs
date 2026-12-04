namespace Shop.Pricing;

/// <summary>
/// Represents a price in euros.
/// </summary>
public sealed class Price
{
    private Price(decimal euros) => Euros = euros;

    /// <summary>
    /// Gets the amount in euros.
    /// </summary>
    public decimal Euros { get; }
}
