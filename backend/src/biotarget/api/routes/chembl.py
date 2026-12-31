from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from biotarget.api.dependencies import get_settings
from biotarget.clients.chembl import ChEMBLClient
from biotarget.clients.opentargets import UpstreamError
from biotarget.config import Settings

router = APIRouter(prefix="/chembl", tags=["chembl"])

# The ID becomes part of the ChEMBL address, so only real ChEMBL IDs may pass.
ChemblId = Annotated[str, Path(pattern=r"^CHEMBL[0-9]{1,12}$")]

@router.get("/targets/{chembl_target_id}")
async def chembl_target(chembl_target_id: ChemblId, settings: Settings = Depends(get_settings)) -> dict[str, Any]:
    client=ChEMBLClient(settings.chembl_base_url,settings.request_timeout_seconds)
    try:
        return await client.target(chembl_target_id)
    except UpstreamError as exc:
        raise HTTPException(status_code=502,detail=str(exc)) from exc
    finally:
        await client.close()

@router.get("/targets/{chembl_target_id}/activities")
async def chembl_activities(chembl_target_id: ChemblId, limit: int = Query(20,ge=1,le=100), settings: Settings = Depends(get_settings)) -> dict[str, Any]:
    client=ChEMBLClient(settings.chembl_base_url,settings.request_timeout_seconds)
    try:
        rows=await client.activities(chembl_target_id,limit)
        return {"target_chembl_id":chembl_target_id,"count":len(rows),"activities":rows,"source":"ChEMBL"}
    except UpstreamError as exc:
        raise HTTPException(status_code=502,detail=str(exc)) from exc
    finally:
        await client.close()
