## Scenario map
S01 — Happy Path: visitor obtains trial pass. Entry: request for a trial pass; outcome: pass issued. Modeled, workshop draft. No other scenarios established; rejection/waiver issues are questions, not fabricated alternatives.

## EventStorming | Process | Gym trial passes | S01 — Trial pass issued
The custom legend image cannot be opened, so all notes use neutral typed labels and relationships are stated semantically. No assumed colors or line-style encoding.
Ordered horizontal groups:
1. A1 [Actor] Visitor initiates C1 [Command] Ask for trial pass, resulting in E1 [Event] Trial pass requested.
2. A2 [Actor] Receptionist initiates C2 [Command] Check identity document. R1 [Read Model / Decision information] Visitor's identity document is used by C2. E2 [Event] Identity document checked (not necessarily verified successfully; no acceptance rule given).
3. A1 [Actor] Visitor initiates C3 [Command] Sign waiver, resulting in E3 [Event] Waiver signed.
4. A2 [Actor] Receptionist initiates C4 [Command] Issue trial pass, resulting in E4 [Event] Trial pass issued.
Actors sit beside their commands; R1 beside C2. Human initiation associations: A1 to C1/C3 and A2 to C2/C4; action-to-result associations: C1/E1, C2/E2, C3/E3, C4/E4. Required-information association R1/C2 is non-directional semantically. Do not encode graphical styles until actual legend is read. Groups are chronologically ordered with no inferred causal connectors between them.
H1 [Hot Spot] At identity check: what constitutes acceptable identification? H2 [Hot Spot] At waiver/pass issue: does pass issuance depend on specific verification or waiver criteria? No new guards, policies, actor obligations or data collection assumed.
## Evidence outside model
Each of the four actions and roles is supplied in the prompt; the four corresponding facts express their observed completion. The document is decision information, not a timeline event. H1/H2 are missing details. One editable text view, no board writes, legend unverified.
