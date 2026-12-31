import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from biotarget.api.dependencies import get_settings
from biotarget.api.routes import chembl, demo, discovery, health, targets
from biotarget.repositories.graph_repository import GraphRepository


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    settings=get_settings()
    logging.basicConfig(level=getattr(logging,settings.log_level,logging.INFO))
    GraphRepository(settings.sqlite_path).initialise()
    yield

def create_app() -> FastAPI:
    settings=get_settings()
    app=FastAPI(title="BioTarget Graph API",version="0.1.0",description="Evidence-linked target discovery workbench. Research use only.",lifespan=lifespan)
    app.add_middleware(CORSMiddleware,allow_origins=list(settings.cors_origins),allow_credentials=False,allow_methods=["GET","POST"],allow_headers=["*"])
    app.include_router(health.router,prefix="/api/v1")
    app.include_router(discovery.router,prefix="/api/v1")
    app.include_router(targets.router,prefix="/api/v1")
    app.include_router(chembl.router,prefix="/api/v1")
    app.include_router(demo.router,prefix="/api/v1")
    return app

app=create_app()
