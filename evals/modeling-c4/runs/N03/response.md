Here is a UML sequence diagram showing a payment attempt with one retry. I assume only transient failures are retryable, and both attempts use the same idempotency key to avoid duplicate charges.

```mermaid
sequenceDiagram
    actor Customer
    participant App as Checkout
    participant Pay as Payment Service
    participant Gateway as Payment Gateway

    Customer->>App: Pay
    App->>Pay: Submit payment
    Pay->>Gateway: Charge(idempotencyKey)
    alt Payment succeeds
        Gateway-->>Pay: Success
        Pay-->>App: Payment confirmed
        App-->>Customer: Confirmation
    else Retryable failure
        Gateway-->>Pay: Temporary failure
        Note over Pay: Wait before retry
        Pay->>Gateway: Charge(same idempotencyKey)
        alt Retry succeeds
            Gateway-->>Pay: Success
            Pay-->>App: Payment confirmed
            App-->>Customer: Confirmation
        else Retry fails
            Gateway-->>Pay: Failure
            Pay-->>App: Payment unsuccessful
            App-->>Customer: Payment failed
        end
    else Non-retryable decline
        Gateway-->>Pay: Declined
        Pay-->>App: Payment declined
        App-->>Customer: Payment declined
    end
```

The vertical lifelines identify the participants, the arrows show messages and responses, and the `alt` frames describe mutually exclusive outcomes. A definitive decline should not be retried automatically. If a timeout leaves payment status uncertain, the payment service should reconcile the status with the gateway rather than risk a second charge.
