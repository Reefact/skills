# The contract grid

A comment answers five questions, from certain sources only (see `SKILL.md`, "Sources of
intention"). Anything a caller cannot rely on stays out.

## Contents
- The grid
- What never goes in a comment
- Implementation that looks like contract
- Examples
- Questions

## The grid

| Question | Where it goes |
| - | - |
| 1. What the member does or returns (postcondition) | `<summary>`: one sentence that states the effect the member exists for, not its name reworded ("Deletes the empty files of the store.", not "Compacts the store."). `<returns>`: the value, including any distinct value for a distinct case. |
| 2. What the caller must guarantee (precondition) | Enforced by a throw: the `<exception>` entry only, not repeated in `<param>`. Not enforced (the caller's duty, such as a sorted list): in `<param>`, and always ask what happens when the caller breaks it: an unspecified result, or a behaviour callers may rely on. |
| 3. How it fails, and how the caller learns it | `<exception>` for a throw; the failure cases of `<returns>` for an error returned as a value. See `references/errors.md`. |
| 4. What is explicitly not guaranteed | `<remarks>`, only when a source of rank 1 to 3 states it ("the order is unspecified"). Never inferred. |
| 5. Hidden inputs and outputs | An effect beyond what the member exists for (a file read by a tax computation, a ledger write). Reported as a choice (document or move out). Written in `<remarks>` only once the user chooses to document it. The effect the member exists for (`Compact` deletes, `Save` writes) is question 1, not a side effect. |

## What never goes in a comment

- What the signature already says: types, `out`, nullability annotations.
- How the member works: the algorithm, the data structure, complexity, caching, which callee it
  delegates to.
- The text of human-readable error messages.
- An `<example>`, unless the user asks for one: an uncompiled example drifts.
- Notes about the current implementation, even labelled "not guaranteed" or "currently".

## Implementation that looks like contract

These come from reading the code or from running it. Each one is uncertain until a source
states it, so ask, and leave it out meanwhile:
- the order of results, or which match is returned when there are several;
- case sensitivity, trimming or any normalisation of inputs;
- thread safety, either way;
- a live view versus a copy, or the effect of changes made during enumeration;
- rounding mode, precision, culture, time zone;
- what happens with input no guard rejects (unsorted input, an empty list): write the
  precondition, ask whether the result is then unspecified;
- exceptions thrown by callees (see `references/errors.md`, cases B and C);
- file names, paths, keys, settings the member reads;
- default values, and whether a parameter is "only validated" or "not used".

A behaviour you checked by running a throwaway program is still implementation. A test in the
repository that asserts it is a strong hint (source 3). A test can still check an
implementation detail, so if you doubt it, ask.

## Examples

The code:

```csharp
public int IndexOf(Track track)
{
    ArgumentNullException.ThrowIfNull(track);
    for (int i = 0; i < _tracks.Count; i++)
    {
        if (_tracks[i].Id == track.Id) return i;
    }
    return -1;
}

public IReadOnlyList<Track> Tracks => _tracks;
```

Wrong: the implementation becomes a promise.

```csharp
/// <summary>Returns the index of the first track with the same Id, in O(n).</summary>
/// <returns>The index of the first match, or -1. Tracks are compared by Id.</returns>
...
/// <summary>Gets a live view of the tracks; do not modify the playlist while enumerating.</summary>
```

Right: only the certain contract, and two questions in the report.

```csharp
/// <summary>
/// Searches for a track in the playlist.
/// </summary>
/// <param name="track">The track to locate.</param>
/// <returns>
/// The zero-based index of <paramref name="track"/> in the playlist, or -1 if the playlist does
/// not contain it.
/// </returns>
/// <exception cref="ArgumentNullException"><paramref name="track"/> is <see langword="null"/>.</exception>
...
/// <summary>
/// Gets the tracks of the playlist.
/// </summary>
```

## Questions

Ask only about a member whose comment you write or change in this pass, or whose comment has a
finding. A correct comment you leave in place raises no question: do not ask whether to add
thread safety, storage or normalisation details to it.

Questions come together at the end of the report, numbered, one per uncertain behaviour:

```text
1. Playlist.IndexOf returns the first match when a track appears twice, and matches tracks by
   Id. Are these commitments? If so, <returns> will say "the first occurrence" and "compared
   by Id".
2. Playlist.Tracks returns the internal list, so it reflects later changes. Is that a
   commitment, or may it become a copy? If it is one, the summary will say so.
```

An answer from the user is a source of rank 1: apply it in the same session.
