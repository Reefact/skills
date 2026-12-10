# DEC0003 — Store all database timestamps in UTC

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

Services run in three time zones. The timestamps stored in the database need a single
reference.

## Decision

We store every timestamp in the database in UTC.

## Rationale

Services run in three time zones, and the stored timestamps need one reference; UTC is a single
time reference that applies identically to all of them.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
