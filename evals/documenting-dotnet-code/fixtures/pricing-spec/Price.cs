using System.Globalization;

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

    public static Price FromEuros(decimal amount)
    {
        NonNegativeAmount.Ensure(amount);
        return new Price(amount);
    }

    public static Price Parse(string text)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(text);
        return FromEuros(decimal.Parse(text, CultureInfo.InvariantCulture));
    }
}
