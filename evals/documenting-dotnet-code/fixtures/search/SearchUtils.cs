namespace Algorithms;

/// <summary>
/// Provides search algorithms over lists of integers.
/// </summary>
public static class SearchUtils
{
    public static int BinarySearch(IReadOnlyList<int> values, int target)
    {
        ArgumentNullException.ThrowIfNull(values);

        int low = 0;
        int high = values.Count - 1;
        int found = -1;
        while (low <= high)
        {
            int mid = low + (high - low) / 2;
            if (values[mid] == target)
            {
                found = mid;
                high = mid - 1;
            }
            else if (values[mid] < target)
            {
                low = mid + 1;
            }
            else
            {
                high = mid - 1;
            }
        }

        return found;
    }
}
