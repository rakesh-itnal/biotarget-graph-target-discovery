from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from biotarget.api.dependencies import get_settings
from biotarget.clients.opentargets import OpenTargetsClient, UpstreamError
from biotarget.config import Settings

router = APIRouter(tags=["targets"])

@router.get("/targets/{ensembl_id}")
async def target_annotation(ensembl_id: str, settings: Settings = Depends(get_settings)) -> dict[str, Any]:
    client = OpenTargetsClient(settings.opentargets_graphql_url, settings.request_timeout_seconds)
    try:
        result = await client.target(ensembl_id)
        target = result.get("target")
        if target is None:
            raise HTTPException(status_code=404, detail="Target identifier was not found by Open Targets")
        return {"target": target, "source": "Open Targets Platform", "source_url": settings.opentargets_graphql_url}
    except UpstreamError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    finally:
        await client.close()
