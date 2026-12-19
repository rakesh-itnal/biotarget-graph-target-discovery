# ADR 0001: source-first modular design

## Status
Accepted.

## Context
Biological knowledge graphs combine heterogeneous identifiers, scoring semantics, licensing, and source updates. Coupling upstream payloads directly to UI components makes schema migration and provenance difficult.

## Decision
Use isolated source clients, typed normalised models, a small relational cache, and explicit graph/ranking services. Keep upstream source IDs and retrieval time on stored relationships.

## Consequences
Adapters can be updated independently as APIs evolve. The SQLite store remains a local cache and not a complete graph-database replacement.
