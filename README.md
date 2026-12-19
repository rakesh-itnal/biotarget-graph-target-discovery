# BioTarget Graph — Evidence-linked target discovery workbench

BioTarget Graph is a research software project for exploring target–disease associations, reviewing supporting evidence sources, linking known bioactivity from ChEMBL, and producing an explainable target-prioritisation view. It combines public bioinformatics resources with a provenance-aware SQLite graph and a React interface.

> **Research use only.** This software does not identify clinically validated targets, recommend therapies, establish causality, or replace expert review. An Open Targets association score is a resource-provided evidence aggregation score, not a probability of therapeutic success. ChEMBL activity records are assay-specific observations and must be interpreted in assay context.

## Capabilities
- Retrieve target–disease associations from the Open Targets Platform 26.12 GraphQL API.
- Inspect score and source-level association evidence with page-based pagination.
- Retrieve gene-target annotations by Ensembl gene ID.
- Query ChEMBL target and activity endpoints when a ChEMBL target identifier is supplied.
- Persist targets, diseases, evidence records, provenance, and refresh timestamps in SQLite.
- Build a graph response with target and disease nodes, association edges, and source references.
- Calculate a transparent, configurable research prioritisation heuristic with a component-level explanation.
- Explore a clearly labelled synthetic demo graph without external API access.

## Architecture
React/TypeScript UI → FastAPI routes → domain services → Open Targets / ChEMBL adapters → normalisation → SQLite graph repository → graph and ranking services.

External data is not silently blended: each association records its originating resource, retrieval timestamp, and source identifier when supplied. The local database is a cache/research workspace, not a replacement for the upstream knowledge bases.

## Quick start — Windows PowerShell
From the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e "backend[dev]"
Copy-Item .env.example .env
python -m biotarget.cli init-db
uvicorn biotarget.main:app --app-dir backend\src --reload --host 127.0.0.1 --port 8000
```

In a second terminal:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Open the Vite URL (normally http://localhost:5173). API documentation is at http://127.0.0.1:8000/docs.

## Example API calls

```text
GET /api/v1/health
GET /api/v1/discovery/diseases/MONDO_0004979/targets?page_index=0&page_size=20
GET /api/v1/targets/ENSG00000169194
GET /api/v1/graph/diseases/MONDO_0004979?page_index=0&page_size=20
GET /api/v1/rank/diseases/MONDO_0004979?page_index=0&page_size=20
POST /api/v1/demo/load
```

The Ensembl ID and EFO/MONDO disease identifier should be validated against the source resource before use.

## Quality checks

```powershell
pytest backend\tests -q
ruff check --config backend/pyproject.toml backend\src backend\tests
mypy --config-file backend/pyproject.toml backend\src
cd frontend
npm run typecheck
npm run build
```

## Data sources and versions
- **Open Targets Platform:** current GraphQL entry point `https://api.platform.opentargets.org/graphql`. The Platform's 26.12 release introduced a new, non-backwards-compatible GraphQL schema and page-based `count`/`rows` pagination. This code uses that newer query shape.
- **ChEMBL:** REST API for curated bioactivity, target, assay, and molecule information. Activity values must be compared only with relevant assay metadata and units.
- **Reactome (roadmap):** pathway context can be added through its REST Content Service; not represented as live evidence in this initial release.

Always record the data-source URL, retrieval time, data release where available, and the query/identifier used. Review each source's data-access and licence terms before redistribution.

## Research interpretation and limitations
- Association scores are not clinical efficacy scores or causal estimates.
- A target–disease association does not prove that modulating the target will help patients.
- Data availability and source coverage vary by disease and gene. Missing evidence is not evidence of no relationship.
- The prioritisation heuristic is deliberately transparent and is not trained or clinically validated.
- ChEMBL IC50/Ki/Kd/EC50 values are not interchangeable without assay context.
- Synthetic demo records are invented examples and must never be cited as biological facts.

## Repository map
- `backend/src/biotarget/`: API, domain, clients, graph storage, ranking
- `backend/tests/`: unit and API tests
- `frontend/`: React + TypeScript research dashboard
- `docs/`: architecture, data provenance, model/ranking card, safety, operations, ADRs
- `infra/`: Docker Compose and reverse-proxy configuration
- `configs/`: ranking weights and app configuration examples

## License
Application source code is MIT licensed. Open Targets, ChEMBL, Reactome, and any other external resources retain their own terms and attribution requirements.
