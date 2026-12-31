import json

import httpx
import pytest
from biotarget.clients.chembl import ChEMBLClient
from biotarget.clients.opentargets import DISEASE_TARGET_QUERY, OpenTargetsClient


@pytest.mark.asyncio
async def test_opentargets_client_uses_page_variables():
    seen = {}
    def handler(request: httpx.Request) -> httpx.Response:
        seen.update(json.loads(request.content))
        return httpx.Response(200, json={"data": {"disease": {"id": "MONDO_X", "name": "Test", "associatedTargets": {"count": 0, "rows": []}}}})
    client = OpenTargetsClient("https://example.test/graphql", transport=httpx.MockTransport(handler))
    try:
        result = await client.disease_targets("MONDO_X", 2, 15)
        assert result["disease"]["id"] == "MONDO_X"
        assert seen["variables"]["page"] == {"index": 2, "size": 15}
        assert "page: Page!" in DISEASE_TARGET_QUERY
    finally:
        await client.close()

@pytest.mark.asyncio
async def test_chembl_client_parses_activity_rows():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"activities": [{"activity_id": 123, "standard_type": "IC50", "standard_value": "12"}]})
    client = ChEMBLClient("https://example.test/api/data", transport=httpx.MockTransport(handler))
    try:
        rows = await client.activities("CHEMBL_TARGET_X", limit=5)
        assert rows[0]["standard_type"] == "IC50"
    finally:
        await client.close()
