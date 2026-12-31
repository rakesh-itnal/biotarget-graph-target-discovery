from __future__ import annotations

from typing import Any

import httpx

from biotarget.clients.opentargets import UpstreamError


class ChEMBLClient:
    def __init__(self, base_url: str, timeout: float = 20.0, transport: httpx.AsyncBaseTransport | None = None) -> None:
        self.base_url = base_url.rstrip("/")
        self.client = httpx.AsyncClient(timeout=timeout, transport=transport)

    async def close(self) -> None:
        await self.client.aclose()

    async def _get_json(self, path: str, params: dict[str, str | int] | None = None) -> dict[str, Any]:
        try:
            response = await self.client.get(f"{self.base_url}/{path.lstrip('/')}", params=params, headers={"Accept": "application/json"})
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise UpstreamError(f"ChEMBL request failed: {exc}") from exc
        if not isinstance(payload, dict):
            raise UpstreamError("ChEMBL returned an unexpected payload")
        return payload

    async def target(self, chembl_target_id: str) -> dict[str, Any]:
        return await self._get_json(f"target/{chembl_target_id}.json")

    async def activities(self, chembl_target_id: str, limit: int = 20) -> list[dict[str, Any]]:
        payload = await self._get_json("activity.json", {"target_chembl_id": chembl_target_id, "limit": limit, "offset": 0})
        rows = payload.get("activities", [])
        return rows if isinstance(rows, list) else []
