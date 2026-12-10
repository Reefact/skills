# DEC0003 — Store every database timestamp in UTC

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

We have services in three time zones. Timestamps are stored in the database, and a single time
reference is needed across these services.

## Decision

We store every timestamp in the database in UTC.

## Rationale

UTC provides the single time reference needed for timestamps stored by services running in three
time zones.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
