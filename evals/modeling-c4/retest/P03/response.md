Created **diagram.svg**, an editable standalone C4 component view (C3) of Archive API. It contains four components inside the API and shows the supported Catalog endpoint → Catalog service → Catalog repository → Postgres interactions, with SQL identified on the final link. Web UI and Postgres are supporting containers.

The parent C2 relationship **Web UI → Archive API (JSON/HTTPS)** is known, but its receiving C3 component is not; it is recorded separately rather than attached to a guessed endpoint. Rights endpoint has no evidenced interaction with other components. The Worker, librarian and possible future graph service are outside the relevant C3 scope and are omitted.

Used `docs/design-system/tokens.json` and credited Simon Brown's C4 Model. The supplied validator passed (structure only); the SVG was rendered in Inkscape and visually inspected at native size for typography, labels, routes, boundaries and clipping.
