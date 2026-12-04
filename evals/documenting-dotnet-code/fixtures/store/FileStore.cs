namespace Storage;

public sealed class FileStore : IStore
{
    private readonly string _directory;

    public FileStore(string directory)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(directory);
        _directory = directory;
    }

    public void Save(string key, byte[] payload)
    {
        ArgumentNullException.ThrowIfNull(key);
        ArgumentNullException.ThrowIfNull(payload);
        File.WriteAllBytes(Path.Combine(_directory, key), payload);
    }

    public byte[]? Load(string key)
    {
        ArgumentNullException.ThrowIfNull(key);
        string path = Path.Combine(_directory, key);
        return File.Exists(path) ? File.ReadAllBytes(path) : null;
    }

    public void Compact()
    {
        foreach (string file in Directory.GetFiles(_directory))
        {
            if (new FileInfo(file).Length == 0)
            {
                File.Delete(file);
            }
        }
    }
}
