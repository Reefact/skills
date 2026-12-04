namespace Exchange;

/// <summary>
/// Converts amounts using a fixed exchange rate.
/// </summary>
public sealed class Converter
{
    /// <summary>
    /// Builds a converter.
    /// </summary>
    /// <param name="rate">The exchange rate; must be positive.</param>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="rate"/> is zero or negative.</exception>
    public Converter(decimal rate)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(rate);
        Rate = rate;
    }

    /// <summary>
    /// Returns the exchange rate used by this converter.
    /// </summary>
    public decimal Rate { get; }

    /// <summary>
    /// Converts an amount with the exchange rate.
    /// </summary>
    /// <param name="amount">The amount to convert.</param>
    /// <returns>The converted amount.</returns>
    public decimal Convert(decimal amount, string currency)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(currency);

        return amount * Rate;
    }

    /// <summary>
    /// True when the rate is exactly one.
    /// </summary>
    public bool IsIdentity => Rate == 1m;
}
