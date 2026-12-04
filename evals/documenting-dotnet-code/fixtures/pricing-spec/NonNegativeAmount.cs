namespace Shop.Pricing;

internal static class NonNegativeAmount
{
    public static void Ensure(decimal amount)
    {
        if (amount < 0)
        {
            throw new DomainException("PRICE_NEGATIVE");
        }
    }
}
