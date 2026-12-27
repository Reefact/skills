# C4 deployment diagram specification — Production

**Scope:** Production only. This is a supporting deployment view, not a C2 logical container view. It shows where instances of existing logical containers run.

## Deployment hierarchy

| ID | Name | C4 deployment element type | Parent / logical identity |
|---|---|---|---|
| prod | Production | Deployment environment | — |
| lb | Load balancer | Infrastructure node | Production; hosting details unknown |
| vm1 | Linux VM 1 | Deployment node | Production |
| docker1 | Docker | Deployment node | Linux VM 1 |
| api1 | Archive API — instance 1 | Container instance | Docker on VM 1; logical identity: Archive API |
| vm2 | Linux VM 2 | Deployment node | Production |
| docker2 | Docker | Deployment node | Linux VM 2 |
| api2 | Archive API — instance 2 | Container instance | Docker on VM 2; same logical identity: Archive API |
| db-server | Managed database server | Deployment node | Production |
| db1 | Postgres schema — instance | Container instance | Managed database server; logical identity: Postgres schema |

The numbers on the VM and API instance labels are diagram identifiers, not actual hostnames. The two API instances represent the same logical container deployed twice, not two distinct C2 containers.

## Communication relationships

| From | To | Label | Protocol |
|---|---|---|---|
| Load balancer | Archive API — instance 1 | Sends requests | HTTPS |
| Load balancer | Archive API — instance 2 | Sends requests | HTTPS |

Do not connect either API instance to the Postgres schema: no database communication was supplied. The containment of the schema in the managed server is known; it is not evidence of network traffic.

## Visual conventions

Use a frame titled “Production” and nested frames for each Linux VM and its Docker runtime. Distinguish the load balancer as infrastructure, and identify the API replicas explicitly as container instances sharing the same logical name. Draw only the two directed, labeled communication arrows and include a legend for deployment nodes, infrastructure nodes, instances and arrows.

## Unknown and excluded

- Load balancer placement and routing algorithm, upstream clients, network zones and database endpoints.
- API-to-database connections, replication, failover, VM placement, geographic distribution and availability guarantees.
- Staging: no evidence; excluded from this production view.

No diagram or file has been created; this is the requested specification only.
