Here is a UML sequence diagram with lifelines, explicit `alt` combined fragments and one bounded retry. I assume a retryable failure or timeout can be resolved using the **same idempotency key** for the same payment attempt, so a retry does not intentionally create a second charge.

```mermaid
sequenceDiagram
    actor Customer
    participant App as Checkout
    participant Payment as Payment Service
    participant PSP as Payment Provider

    Customer->>App: Pay
    App->>Payment: Pay(orderId, amount)
    Payment->>Payment: Obtain idempotency key for attempt
    Payment->>PSP: Charge(amount, key)
    alt Payment succeeded
        PSP-->>Payment: Success(transactionId)
        Payment-->>App: Paid
        App-->>Customer: Confirmation
    else Definitive decline
        PSP-->>Payment: Declined
        Payment-->>App: Declined
        App-->>Customer: Payment failed
    else Retryable failure or timeout
        Note over Payment: Wait for bounded backoff
        Payment->>PSP: Charge(amount, same key)
        alt Retry succeeded or previous success recovered
            PSP-->>Payment: Success(transactionId)
            Payment-->>App: Paid
            App-->>Customer: Confirmation
        else Definitive decline
            PSP-->>Payment: Declined
            Payment-->>App: Declined
            App-->>Customer: Payment failed
        else Result still unresolved
            PSP-->>Payment: Timeout or no final result
            Payment-->>App: Pending reconciliation
            App-->>Customer: Payment status pending
        end
    end
```

- A definitive decline is not automatically retried.
- A timeout does not establish that the charge failed. Stop automatic retries after the configured limit, and reconcile an uncertain payment instead of starting another charge.
- The example assumes provider support for idempotent retry; confirm its actual guarantees. One retry and the participant names are illustrative design choices.
