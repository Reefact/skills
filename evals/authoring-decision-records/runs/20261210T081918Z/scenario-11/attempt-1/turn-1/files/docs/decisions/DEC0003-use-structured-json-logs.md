# DEC0003 — Use structured JSON logs

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| Unknown | Accepted | | |

## Context

Our log aggregator only indexes logs in JSON format.

## Decision

We emit our logs as structured JSON.

## Rationale

Because the log aggregator only indexes JSON, logs in any other format would not be indexed. Emitting JSON is what makes our logs indexed by the aggregator.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
