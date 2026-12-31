from __future__ import annotations

from typing import Any

from biotarget.clients.opentargets import OpenTargetsClient
from biotarget.repositories.graph_repository import GraphRepository
from biotarget.services.normalizer import normalise_disease_targets


class DiscoveryService:
    def __init__(self, client: OpenTargetsClient, repository: GraphRepository, endpoint: str) -> None:
        self.client = client
        self.repository = repository
        self.endpoint = endpoint

    async def discover_disease_targets(self, disease_id: str, page_index: int, page_size: int) -> dict[str, Any]:
        payload = await self.client.disease_targets(disease_id, page_index, page_size)
        records, count = normalise_disease_targets(payload, disease_id, self.endpoint)
        self.repository.upsert_associations(records)
        return {"disease_id": disease_id, "count": count, "page_index": page_index, "page_size": page_size, "records": [item.model_dump(mode="json") for item in records]}
