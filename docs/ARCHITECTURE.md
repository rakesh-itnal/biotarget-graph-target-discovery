# Architecture

## Request flow
1. Browser sends disease identifier and page controls to FastAPI.
2. OpenTargetsClient posts a GraphQL query to the current Open Targets endpoint.
3. Normaliser converts source payload into typed association records while retaining source URL, retrieval time, and per-datasource scores.
4. GraphRepository transactionally upserts targets, diseases, and associations into SQLite.
5. Graph and ranking services build a small NetworkX view and a deterministic weighted evidence-coverage heuristic.
6. Frontend renders the target relationships, evidence sources, and scoring components.

## External services
- Open Targets Platform GraphQL: target/disease annotations and target–disease aggregate associations.
- ChEMBL REST: target and assay-activity details for a known ChEMBL target identifier.

## Design decisions
- Source adapters are isolated from routes and domain models.
- The local graph is a cache, not the authoritative data source.
- SQLite is sufficient for a single-user research prototype; larger multi-user deployments should consider PostgreSQL and a dedicated graph store after workload analysis.
- Graph expansion and GNN prediction are not claimed in this version.
