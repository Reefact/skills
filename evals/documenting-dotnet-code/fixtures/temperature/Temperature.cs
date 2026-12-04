namespace Physics;

/// <summary>
/// Represents a thermodynamic temperature.
/// </summary>
public sealed class Temperature
{
    private Temperature(decimal kelvin) => Kelvin = kelvin;

    /// <summary>
    /// Gets the temperature in kelvin.
    /// </summary>
    public decimal Kelvin { get; }

    public static Outcome<Temperature> FromKelvin(decimal kelvin)
    {
        if (kelvin < 0)
        {
            return Outcome<Temperature>.Failure(TemperatureError.BelowAbsoluteZero(kelvin));
        }

        return Outcome<Temperature>.Success(new Temperature(kelvin));
    }
}
