namespace Logistics;

/// <summary>
/// Represents a parcel sent to a destination country.
/// </summary>
public sealed class Shipment
{
    private static readonly HashSet<string> Served = new() { "FR", "BE", "LU" };

    /// <summary>
    /// Initializes a new instance of the <see cref="Shipment"/> class.
    /// </summary>
    /// <param name="id">The shipment identifier.</param>
    /// <param name="destination">The ISO 3166-1 alpha-2 code of the destination country.</param>
    /// <exception cref="ArgumentNullException">Thrown when <paramref name="destination"/> is null.</exception>
    public Shipment(Guid id, string destination)
    {
        ArgumentNullException.ThrowIfNull(destination);
        Id = id;
        Destination = destination;
    }

    /// <summary>
    /// Gets the shipment identifier.
    /// </summary>
    public Guid Id { get; }

    /// <summary>
    /// Gets the ISO 3166-1 alpha-2 code of the destination country.
    /// </summary>
    public string Destination { get; }

    /// <summary>
    /// Gets a value indicating whether the shipment has been delivered.
    /// </summary>
    public bool IsDelivered { get; private set; }

    /// <summary>
    /// Determines whether shipments can be delivered to a country.
    /// </summary>
    /// <param name="country">The ISO 3166-1 alpha-2 code of the country.</param>
    /// <returns>Returns true if the country is served, false otherwise.</returns>
    public static bool CanDeliverTo(string country) => Served.Contains(country);

    /// <summary>
    /// Marks the shipment as delivered.
    /// </summary>
    public void Deliver()
    {
        if (IsDelivered)
        {
            throw new InvalidOperationException("The shipment has already been delivered.");
        }

        IsDelivered = true;
    }
}
