from fastapi import APIRouter, Depends

from biotarget.api.dependencies import get_repository
from biotarget.repositories.graph_repository import GraphRepository
from biotarget.services.demo import load_synthetic_demo

router=APIRouter(tags=["demo"] )

@router.post("/demo/load")
def load_demo(repository: GraphRepository = Depends(get_repository)) -> dict[str,int|str]:
    count=load_synthetic_demo(repository)
    return {"status":"loaded","records":count,"notice":"Synthetic demo only; not biological evidence."}
