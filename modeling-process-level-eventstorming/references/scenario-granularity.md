# Choosing scenario boundaries

A scenario is a concrete, coherent account of business behavior: an entry situation, meaningful decisions and changes, and a business outcome or explicit handoff. A process may have several scenarios. A scenario is not an individual conditional statement, a component, an actor, a database transaction or a Bounded Context.

## Choose a representative successful journey

Select the successful path that best explains the goal in the agreed scope. Include every major decision or handoff necessary to explain why the outcome is valid; omit technical plumbing. A successful journey can contain meaningful checks, waiting, multiple participants, dependencies and parallel work. It need not use the easiest possible product or customer case. If materially different successful journeys exist, model the most representative one as the Happy Path and consider separate successful variants. Do not declare one universal nominal flow when evidence only supports one variant; name the variant.

## Separate, retain or refer

Consider a separate PLES when a variation has one or more strong business signals:

- a different goal, business outcome, actor objective, or lifecycle consequence;
- a materially different chain of decisions, collaboration or responsibilities (not merely one role changing);
- a recovery, escalation, cancellation or compensation that needs its own story;
- a distinct variant whose inclusion makes the main timeline difficult to narrate or validate;
- a meaningful unresolved process that needs targeted domain-expert discussion. If insufficiently understood, propose it rather than draw a fictitious path.

Keep a variation in its current scenario if it is a concise guard, minor decision, parameter change, or short alternate outcome with the same overall story. A policy or small branch may express it clearly. Combine variations with the same behavior and consequence; record materially different conditions without cloning the whole timeline. A different guard alone does not justify a frame.

Refer to a neighboring process when the current story only needs its trigger, outcome or contractual handoff. Do not import its entire internal workflow. A scenario can span responsibilities or contexts where the story requires it. Do not infer a Bounded Context from a frame boundary.

## A qualitative review, not a quota

Walk each proposed scenario in domain language. If all it says is a sequence of checks or a single decision with no further business behavior, reconsider grouping. If the nominal frame repeatedly detours into exceptions, or the narrator must constantly switch intent and outcome, reconsider splitting. Ask whether a distinct frame would enable a more focused validation conversation. There is no universal sticky count, branching depth, or scenario size. Do not invent numerical thresholds.

Use a small catalog to keep the portfolio coherent:

| ID | Scenario (business goal) | Entry / divergence | Outcome / rejoin | Why separate? | Status |
|---|---|---|---|---|---|
| S01 | Happy Path — ... | ... | ... | Baseline | proposed / modeled / validated |
| S02 | ... | Shared event or other trigger | Rejoin S01 at event, terminate or hand off | ... | ... |

A scenario may diverge from more than one entry or rejoin another scenario. State the actual applicable condition or a question. Use the same event meaning and subject at connection points, not necessarily the same physical note. If no common entry is evidenced, describe the precondition separately. Maintain a distinct map with these relationships; the catalog is not an obligation to model all candidates immediately.

## Invented example for illustration only

In a library, a loan can succeed after membership and availability are checked. Checking two different membership restrictions need not create two frames if both lead to the same decision. A separate reservation/waitlist story may be appropriate when a book is unavailable, since it creates a new commitment and a later handoff. A damaged book return may warrant its own scenario if it creates an inspection and settlement process; an ordinary return is a different process from borrowing if the agreed scope ends at loan registration. These are reasoning examples, not domain rules to import.

