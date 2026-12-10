# DEC0003 — Store all database timestamps in UTC

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

Our services run in three time zones. The timestamps they store in the database need a single
common reference.

## Decision

We store every timestamp in the database in UTC.

## Rationale

Services in three time zones write to the same database, so the stored timestamps need one
reference; UTC is that single reference.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
