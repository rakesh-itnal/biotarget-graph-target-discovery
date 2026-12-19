# Contributing

- Use Python 3.11+ and Node.js 22+.
- Keep API endpoints, timeouts, database paths, page bounds, and ranking weights configurable.
- Add offline tests for source adapters, normalisation, evidence provenance, graph persistence, and ranking.
- Do not commit downloaded biomedical datasets, personal information, environment files, or database snapshots containing restricted data.
- Preserve upstream attribution and licence notices.
- Never describe association scores as clinical probability or causal proof.

Before proposing a change, run backend tests, Ruff, mypy, frontend typecheck, and frontend build. State any check that was not run.
