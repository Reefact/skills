# DEC0001 — Use a single relational database

## Status

| Date | Status | Note | Related minutes |
| - | - | - | - |
| 2024-06-03 | Accepted | | |

## Context

The product is made of one deployable application. The team has limited experience operating
distributed databases. Data volumes are expected to stay small for the next two years.

## Decision

We store all application data in a single relational database.

## Rationale

A single relational database keeps operations simple for a team with limited experience of
distributed databases, and it is sufficient for the expected volumes.

## Alternatives considered

### A distributed database

Considered for future growth. **Rejected because:** the expected volumes do not justify it.

## Consequences

### Positive

Simple operations and transactions across all data.

### Negative

Scaling beyond one instance will require rework.

### Risks

Volumes may grow faster than expected.

### Follow-up actions

Review the decision if volumes approach the limits of one instance.
