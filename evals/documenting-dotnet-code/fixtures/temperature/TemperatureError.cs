namespace Physics;

/// <summary>
/// Provides the errors raised when a temperature cannot be created.
/// </summary>
public static class TemperatureError
{
    /// <summary>
    /// Creates the error for a temperature below absolute zero.
    /// </summary>
    /// <param name="kelvin">The rejected value, in kelvin.</param>
    /// <returns>The error with code <c>TEMPERATURE_BELOW_ABSOLUTE_ZERO</c>.</returns>
    public static Error BelowAbsoluteZero(decimal kelvin) =>
        new("TEMPERATURE_BELOW_ABSOLUTE_ZERO", $"{kelvin} K is below absolute zero.");
}
