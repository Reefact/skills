# AS-IS — Service request

Happy Path / approval (editable specification):

```mermaid
flowchart LR
 A[Actor: Applicant] --> C[Command: Submit request]
 C --> E[Event: Request submitted]
 E --> V[Command: Verify identity]
 E --> F[Command: Authorize fee]
 V --> I[Event: Identity verified]
 F --> J[Event: Fee authorized]
 I --> G{Both succeeded; required documents supplied}
 J --> G
 G --> AP[Command: Approve request]
 R[Actor: Reviewer] --> AP
 AP --> K[Event: Request approved]
 V --> X[Event: Identity verification failed]
 X --> Y[Command: Request correction]
 Y --> Z[Event: Correction requested]
 Z --> RS[Command: Resubmit request]
 A --> RS
 RS --> E
```
The document requirement is a guard; the two branches may finish in either order. Fee authorization is not settlement. Correction returns at resubmission; whether fee authorization must repeat is unknown. Withdrawal: Hot Spot, what happens when the request is withdrawn? No withdrawal behavior modeled.
