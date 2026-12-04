using System.Text.Json;

namespace Checkout;

/// <summary>
/// Computes sales taxes for customer orders.
/// </summary>
public sealed class TaxCalculator
{
    public int ComputeTax(Order order)
    {
        ArgumentNullException.ThrowIfNull(order);

        var rates = JsonSerializer.Deserialize<Dictionary<string, decimal>>(File.ReadAllText("tax-rates.json"))!;
        decimal tax = 0;
        foreach (OrderLine line in order.Lines)
        {
            tax += line.AmountInCents * rates[line.Category];
        }

        int rounded = (int)Math.Round(tax, MidpointRounding.AwayFromZero);
        AccountingLedger.Record(order.Id, rounded);
        return rounded;
    }
}
