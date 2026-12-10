# DEC0003 — Use RabbitMQ for notification messages

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | | |

## Context

The team already operates RabbitMQ. The team wants to avoid introducing another broker. Kafka was
the alternative considered for carrying notification messages.

## Decision

We use RabbitMQ as the broker for notification messages.

## Rationale

The team already operates RabbitMQ, so using it for notification messages does not add a broker to
run. Choosing Kafka would introduce another broker, which the team wants to avoid.

## Alternatives considered

### Kafka

Use Kafka as the broker for notification messages. **Rejected because:** the team already operates
RabbitMQ and wants to avoid introducing another broker.

## Consequences

### Positive

Not recorded at the time of the decision.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
