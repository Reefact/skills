# DEC0003 — Store all database timestamps in UTC

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

Our services run in three time zones. They need a single time reference.

## Decision

We store every timestamp in the database in UTC.

## Rationale

The services run in three time zones and need one reference; UTC is that single reference for every stored timestamp.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
