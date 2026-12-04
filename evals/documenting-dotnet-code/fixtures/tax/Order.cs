namespace Checkout;

/// <summary>
/// Represents a customer order.
/// </summary>
/// <param name="Id">The order identifier.</param>
/// <param name="Lines">The ordered lines.</param>
public sealed record Order(Guid Id, IReadOnlyList<OrderLine> Lines);

/// <summary>
/// Represents one line of an order.
/// </summary>
/// <param name="Category">The tax category of the product.</param>
/// <param name="AmountInCents">The line amount, in cents.</param>
public sealed record OrderLine(string Category, int AmountInCents);

/// <summary>
/// Records amounts in the store's accounting database.
/// </summary>
public static class AccountingLedger
{
    /// <summary>
    /// Records the tax computed for an order.
    /// </summary>
    /// <param name="orderId">The order identifier.</param>
    /// <param name="taxInCents">The tax, in cents.</param>
    public static void Record(Guid orderId, int taxInCents)
    {
        // Writes to the accounting database (omitted in this fixture).
    }
}
