# DEC0003 — Store all database timestamps in UTC

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

The organisation runs services in three time zones. Timestamps are stored in the database.

## Decision

We store every timestamp in the database in UTC.

## Rationale

The services operate in three time zones and need one common reference; storing every timestamp in UTC provides it.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
