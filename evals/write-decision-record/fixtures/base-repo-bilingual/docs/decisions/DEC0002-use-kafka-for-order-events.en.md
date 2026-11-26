# DEC0002 — Use Kafka for order events

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-02-10 | Proposed | | |
| 2026-02-17 | Accepted | | |

## Context

Order events are produced by the checkout service and consumed by billing and shipping. They are
currently exchanged through database polling. Billing and shipping must each receive every order
event.

## Decision

We use Kafka as the broker for order events.

## Rationale

Kafka lets billing and shipping consume the same events independently. Its partitioning
guarantees the strict ordering of events that the warehouse requires.

## Alternatives considered

### Keep database polling

Polling is already in place. **Rejected because:** it does not scale with the number of consumers.

## Consequences

### Positive

Consumers are decoupled from the producer and from each other.

### Negative

A Kafka cluster has to be operated.

### Risks

The cluster may become a single point of failure.

### Follow-up actions

Set up monitoring of consumer lag.
