# Proposed edit — equipment return

No changes at this stage. In the PLES frame, arrange Return recorded (event) → Request inspection automatically (policy) → Request inspection (command) → Inspection requested (event), horizontally. Do not model inspection performed.

Add or retain the loan record as a read-model card outside the main flow; link it to Request inspection with a dotted non-directional connector. Place the valid loan condition beside the command with a dashed non-directional connector. This follows the board's stated legend, not a generic default. Use native attached connectors where available.

Verify the four flow nodes, the three solid arrowheads pointing to the appropriate target, loan record and valid-loan associations with no arrowheads and correct styles, and that connectors do not cross notes or overlap unnecessarily. Verify all exploratory note IDs, contents and positions are unchanged. Existing exploratory notes and comments are outside scope. If it is unclear at which point the valid-loan check applies, ask before attaching it to a specific decision.
