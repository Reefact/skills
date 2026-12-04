namespace Banking;

/// <summary>
/// Represents a bank account identified by its IBAN.
/// </summary>
public sealed class Account
{
    private decimal _balance;

    /// <summary>
    /// Initializes a new instance of the <see cref="Account"/> class.
    /// </summary>
    /// <param name="iban">The IBAN of the account.</param>
    /// <exception cref="ArgumentNullException"><paramref name="iban"/> is <see langword="null"/>.</exception>
    /// <exception cref="ArgumentException"><paramref name="iban"/> is empty or consists only of white-space characters.</exception>
    public Account(string iban)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(iban);
        Iban = iban;
    }

    /// <summary>
    /// Gets the IBAN of the account.
    /// </summary>
    public string Iban { get; }

    /// <summary>
    /// Gets the current balance of the account.
    /// </summary>
    public decimal Balance => _balance;

    /// <summary>
    /// Gets a value that indicates whether the balance is zero.
    /// </summary>
    public bool IsEmpty => _balance == 0;

    /// <summary>
    /// Credits the account with an amount.
    /// </summary>
    /// <param name="amount">The amount to credit.</param>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="amount"/> is zero or negative.</exception>
    public void Deposit(decimal amount)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(amount);
        _balance += amount;
    }

    /// <summary>
    /// Debits the account with an amount if the balance covers it.
    /// </summary>
    /// <param name="amount">The amount to debit.</param>
    /// <returns>
    /// <see langword="true"/> if the balance covered <paramref name="amount"/> and the account was debited;
    /// otherwise, <see langword="false"/>, and the balance is unchanged.
    /// </returns>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="amount"/> is zero or negative.</exception>
    public bool TryWithdraw(decimal amount)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(amount);
        if (amount > _balance)
        {
            return false;
        }

        _balance -= amount;
        return true;
    }
}
