namespace Promotions;

/// <summary>
/// Represents a percentage discount.
/// </summary>
public sealed class Discount
{
    private Discount(decimal percent) => Percent = percent;

    /// <summary>
    /// Gets the discount, in percent.
    /// </summary>
    public decimal Percent { get; }

    public static Discount FromPercent(decimal percent)
    {
        if (percent < 0 || percent >= 100)
        {
            throw new ArgumentOutOfRangeException(nameof(percent), percent, "A discount must be between 0 and 100.");
        }

        return new Discount(percent);
    }
}
