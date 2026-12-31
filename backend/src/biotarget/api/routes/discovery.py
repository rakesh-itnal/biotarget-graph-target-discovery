from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query

from biotarget.api.dependencies import get_repository, get_settings
from biotarget.clients.opentargets import OpenTargetsClient, UpstreamError
from biotarget.config import Settings
from biotarget.repositories.graph_repository import GraphRepository
from biotarget.services.discovery import DiscoveryService
from biotarget.services.graph import graph_metrics
from biotarget.services.ranking import prioritise

router = APIRouter(tags=["discovery"])

@router.get("/discovery/diseases/{disease_id}/targets")
async def disease_targets(disease_id: str, page_index: int = Query(0, ge=0), page_size: int | None = Query(None, ge=1), settings: Settings = Depends(get_settings), repository: GraphRepository = Depends(get_repository)) -> dict[str, Any]:
    size = page_size or settings.default_page_size
    if size > settings.max_page_size:
        raise HTTPException(status_code=422, detail=f"page_size cannot exceed {settings.max_page_size}")
    client = OpenTargetsClient(settings.opentargets_graphql_url, settings.request_timeout_seconds)
    try:
        service = DiscoveryService(client, repository, settings.opentargets_graphql_url)
        return await service.discover_disease_targets(disease_id, page_index, size)
    except UpstreamError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    finally:
        await client.close()

@router.get("/graph/diseases/{disease_id}")
def disease_graph(disease_id: str, repository: GraphRepository = Depends(get_repository)) -> dict[str, Any]:
    graph = repository.graph_for_disease(disease_id)
    graph["metrics"] = graph_metrics(repository, disease_id)
    return graph

@router.get("/rank/diseases/{disease_id}")
def rank_targets(disease_id: str, repository: GraphRepository = Depends(get_repository)) -> dict[str, Any]:
    rows = repository.associations_for_disease(disease_id)
    return {"disease_id": disease_id, "ranking_method": "weighted association score plus evidence-source coverage", "results": [item.model_dump(mode="json") for item in prioritise(rows)]}
