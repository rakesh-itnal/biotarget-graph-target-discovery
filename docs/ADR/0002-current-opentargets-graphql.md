# ADR 0002: Open Targets 26.12 GraphQL endpoint

## Status
Accepted for the initial release.

## Context
Open Targets announced a new non-backwards-compatible GraphQL API with the 26.12 release in December 2026. The older `/api/v4/graphql` endpoint serves older 26.09 data during a temporary migration period and is scheduled for deactivation in February 2027.

## Decision
Use `https://api.platform.opentargets.org/graphql` and current page-index/page-size query shape. Keep endpoint configurable and test normalisation independently of the network.

## Consequences
This release follows the current schema direction. Query fields must be checked against the live schema before upgrades.
