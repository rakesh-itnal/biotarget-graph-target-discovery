from __future__ import annotations

from typing import Any

import httpx


class UpstreamError(RuntimeError):
    pass


DISEASE_TARGET_QUERY = """
query DiseaseTargetAssociations($efoId: String!, $page: Page!) {
  disease(efoId: $efoId) {
    id
    name
    associatedTargets(page: $page) {
      count
      rows {
        target { id approvedSymbol }
        score
        datasourceScores { id score }
      }
    }
  }
}
"""

TARGET_QUERY = """
query TargetAnnotation($ensemblId: String!) {
  target(ensemblId: $ensemblId) {
    id
    approvedSymbol
    biotype
  }
}
"""


class OpenTargetsClient:
    def __init__(self, endpoint: str, timeout: float = 20.0, transport: httpx.AsyncBaseTransport | None = None) -> None:
        self.endpoint = endpoint
        self.client = httpx.AsyncClient(timeout=timeout, transport=transport)

    async def close(self) -> None:
        await self.client.aclose()

    async def _query(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        try:
            response = await self.client.post(self.endpoint, json={"query": query, "variables": variables})
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise UpstreamError(f"Open Targets request failed: {exc}") from exc
        if payload.get("errors"):
            messages = "; ".join(str(item.get("message", "GraphQL error")) for item in payload["errors"])
            raise UpstreamError(f"Open Targets GraphQL error: {messages}")
        data = payload.get("data")
        if not isinstance(data, dict):
            raise UpstreamError("Open Targets response did not contain a data object")
        return data

    async def disease_targets(self, disease_id: str, page_index: int, page_size: int) -> dict[str, Any]:
        return await self._query(DISEASE_TARGET_QUERY, {"efoId": disease_id, "page": {"index": page_index, "size": page_size}})

    async def target(self, ensembl_id: str) -> dict[str, Any]:
        return await self._query(TARGET_QUERY, {"ensemblId": ensembl_id})
