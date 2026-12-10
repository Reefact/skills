# DEC0003 — Use RabbitMQ for order events

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2026-12-10 | Proposed | Proposes to supersede DEC0002 | |
| 2026-12-10 | Accepted | Supersedes DEC0002 | |

## Context

DEC0002 chose Kafka as the broker for order events. That choice no longer holds. The organisation
already operates RabbitMQ and wants to run a single broker.

## Decision

We use RabbitMQ as the broker for order events.

## Rationale

The organisation already operates RabbitMQ, so using it for order events avoids running a second
broker and meets the wish for a single broker.

## Alternatives considered

Not recorded at the time of the decision.

## Consequences

### Positive

A single broker to operate.

### Negative

Not recorded at the time of the decision.

### Risks

Not recorded at the time of the decision.
