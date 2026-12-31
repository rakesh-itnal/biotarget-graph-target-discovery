from pathlib import Path

import pytest
from biotarget.repositories.graph_repository import GraphRepository


@pytest.fixture
def repository(tmp_path: Path) -> GraphRepository:
    return GraphRepository(tmp_path / "test.db")
