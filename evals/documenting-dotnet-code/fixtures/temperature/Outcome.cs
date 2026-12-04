namespace Physics;

/// <summary>
/// Represents the result of an operation that either succeeds with a value or fails with an error.
/// </summary>
/// <typeparam name="T">The type of the value on success.</typeparam>
public sealed class Outcome<T>
{
    private Outcome(T? value, Error? error)
    {
        Value = value;
        Error = error;
    }

    /// <summary>
    /// Gets a value that indicates whether the operation succeeded.
    /// </summary>
    public bool IsSuccess => Error is null;

    /// <summary>
    /// Gets the value produced on success, or the default value on failure.
    /// </summary>
    public T? Value { get; }

    /// <summary>
    /// Gets the error that caused the failure, or <see langword="null"/> on success.
    /// </summary>
    public Error? Error { get; }

    /// <summary>
    /// Creates a successful outcome.
    /// </summary>
    /// <param name="value">The value produced.</param>
    /// <returns>A successful outcome that carries <paramref name="value"/>.</returns>
    public static Outcome<T> Success(T value) => new(value, null);

    /// <summary>
    /// Creates a failed outcome.
    /// </summary>
    /// <param name="error">The error that caused the failure.</param>
    /// <returns>A failed outcome that carries <paramref name="error"/>.</returns>
    public static Outcome<T> Failure(Error error) => new(default, error);
}

/// <summary>
/// Represents a domain error identified by a stable code.
/// </summary>
/// <param name="Code">The stable code of the error.</param>
/// <param name="Message">A diagnostic message for developers.</param>
public sealed record Error(string Code, string Message);
