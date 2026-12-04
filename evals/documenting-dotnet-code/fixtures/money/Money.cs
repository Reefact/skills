namespace Finance;

/// <summary>
/// Money class.
/// </summary>
public sealed class Money
{
    /// <summary>
    /// Initializes a new instance of the <see cref="Money"/> class.
    /// </summary>
    /// <param name="amount">The amount.</param>
    /// <param name="currency">The ISO 4217 currency code.</param>
    public Money(decimal amount, string currency)
    {
        Amount = amount;
        Currency = currency;
    }

    /// <summary>
    /// Gets the amount.
    /// </summary>
    public decimal Amount { get; }

    /// <summary>
    /// Gets the ISO 4217 currency code.
    /// </summary>
    public string Currency { get; }

    /// <summary>
    /// Is zero.
    /// </summary>
    public bool IsZero => Amount == 0;

    /// <summary>
    /// Adds.
    /// </summary>
    /// <param name="other">The other money.</param>
    /// <returns>The sum.</returns>
    /// <exception cref="ArgumentNullException">Thrown when other is null.</exception>
    public Money Add(Money other)
    {
        if (other.Currency != Currency)
        {
            throw new InvalidOperationException("Currencies differ.");
        }

        return new Money(Amount + other.Amount, Currency);
    }

    /// <summary>
    /// Splits the amount into equal parts.
    /// </summary>
    /// <param name="parts">The number of parts.</param>
    /// <returns>The amount of one part.</returns>
    /// <exception cref="DivideByZeroException">Thrown when parts is zero.</exception>
    public Money Divide(int parts)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(parts);

        return new Money(Amount / parts, Currency);
    }

    /// <summary>
    /// Rounds the amount to two decimals.
    /// </summary>
    /// <returns>The rounded amount, or <see langword="null"/> if the amount is already rounded.</returns>
    public decimal Round() => Math.Round(Amount, 2);
}
