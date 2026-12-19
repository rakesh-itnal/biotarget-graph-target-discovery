from fastapi import APIRouter, Depends, HTTPException, Query
from biotarget.api.dependencies import get_settings
from biotarget.clients.chembl import ChEMBLClient
from biotarget.clients.opentargets import UpstreamError
from biotarget.config import Settings

router = APIRouter(prefix="/chembl", tags=["chembl"] )

@router.get("/targets/{chembl_target_id}")
async def chembl_target(chembl_target_id: str, settings: Settings = Depends(get_settings)) -> dict:
    client=ChEMBLClient(settings.chembl_base_url,settings.request_timeout_seconds)
    try:
        return await client.target(chembl_target_id)
    except UpstreamError as exc:
        raise HTTPException(status_code=502,detail=str(exc)) from exc
    finally:
        await client.close()

@router.get("/targets/{chembl_target_id}/activities")
async def chembl_activities(chembl_target_id: str, limit: int = Query(20,ge=1,le=100), settings: Settings = Depends(get_settings)) -> dict:
    client=ChEMBLClient(settings.chembl_base_url,settings.request_timeout_seconds)
    try:
        rows=await client.activities(chembl_target_id,limit)
        return {"target_chembl_id":chembl_target_id,"count":len(rows),"activities":rows,"source":"ChEMBL"}
    except UpstreamError as exc:
        raise HTTPException(status_code=502,detail=str(exc)) from exc
    finally:
        await client.close()
