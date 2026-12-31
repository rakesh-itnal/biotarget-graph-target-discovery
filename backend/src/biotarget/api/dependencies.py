from functools import lru_cache

from biotarget.config import Settings
from biotarget.repositories.graph_repository import GraphRepository


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings.from_env()

@lru_cache(maxsize=1)
def get_repository() -> GraphRepository:
    return GraphRepository(get_settings().sqlite_path)
