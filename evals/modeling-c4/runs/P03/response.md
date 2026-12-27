Created [diagram.svg](diagram.svg), an editable **C4 component (C3)** view scoped to Archive API, using the supplied `docs/design-system/tokens.json`.

The four components are Catalog endpoint, Catalog service, Catalog repository and Rights endpoint. The evidenced catalog interactions and SQL write are shown; Rights endpoint remains unconnected because no component interaction is supplied.

**Unresolved parent relationship:** Web UI calls Archive API over JSON/HTTPS at C2, but the receiving component is unspecified. The diagram retains Web UI as a supporting container and records that parent-level relationship separately rather than connecting it to a guessed endpoint. The worker, librarian and hypothetical future graph service are omitted.

The native SVG passed the structure validator, and its Inkscape render was visually inspected for membership, arrow direction, text placement, contrast and clipping.
