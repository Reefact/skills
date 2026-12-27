## C4 deployment diagram specification — Archive, Production

**Scope:** Production only. This describes where instances of the existing logical containers run, rather than redefining their logical container architecture.

### Nodes and instances

- **Production** — deployment environment
  - **Load balancer** — infrastructure node
  - **Linux VM 1** — deployment node; technology: Linux VM
    - **Docker** — nested deployment node
      - **Archive API — instance 1** — container instance of Archive API
  - **Linux VM 2** — deployment node; technology: Linux VM
    - **Docker** — nested deployment node
      - **Archive API — instance 2** — container instance of the same Archive API container
  - **Managed database server** — deployment node
    - **Postgres schema — instance 1** — datastore container instance

### Directed relationships

| Source | Destination | Label |
|---|---|---|
| Load balancer | Archive API — instance 1 | Forwards API requests [HTTPS] |
| Load balancer | Archive API — instance 2 | Forwards API requests [HTTPS] |

Both API instances represent the same logical C4 container. The Postgres schema instance is hosted by the managed database server.

The legend should distinguish deployment nodes, infrastructure nodes, container instances and directed runtime relationships.

### Not specified

- Traffic between API instances and the database.
- Load-balancing strategy, networking, VM placement, database replication or availability guarantees.
- Staging environment or its topology.

Do not draw relationships for unknown traffic or infer high availability from the presence of two API instances. This is a production deployment specification only; no diagram or file has been created.
