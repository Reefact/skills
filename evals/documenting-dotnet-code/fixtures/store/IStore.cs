namespace Storage;

/// <summary>
/// Stores byte payloads under string keys.
/// </summary>
public interface IStore
{
    /// <summary>
    /// Saves a payload under a key, replacing any payload already stored under that key.
    /// </summary>
    /// <param name="key">The key.</param>
    /// <param name="payload">The payload to store.</param>
    /// <exception cref="ArgumentNullException"><paramref name="key"/> or <paramref name="payload"/> is <see langword="null"/>.</exception>
    void Save(string key, byte[] payload);

    /// <summary>
    /// Loads the payload stored under a key.
    /// </summary>
    /// <param name="key">The key.</param>
    /// <returns>The stored payload, or <see langword="null"/> if no payload is stored under <paramref name="key"/>.</returns>
    /// <exception cref="ArgumentNullException"><paramref name="key"/> is <see langword="null"/>.</exception>
    byte[]? Load(string key);
}
