import pytest
from biotarget.main import app
from fastapi.testclient import TestClient


def test_health():
    with TestClient(app) as client:
        response=client.get("/api/v1/health")
        assert response.status_code==200
        assert response.json()["status"]=="ok"


@pytest.mark.parametrize("bad_id", ["EGFR", "CHEMBL203%3Fformat=xml", "..%2F..%2Fstatus", "CHEMBL"])
def test_chembl_routes_refuse_anything_but_a_chembl_id(bad_id, monkeypatch):
    async def unexpected(*args, **kwargs):
        raise AssertionError("ChEMBL must not be called")

    monkeypatch.setattr("biotarget.clients.chembl.ChEMBLClient._get_json", unexpected)
    with TestClient(app) as client:
        for path in (f"/api/v1/chembl/targets/{bad_id}", f"/api/v1/chembl/targets/{bad_id}/activities"):
            assert client.get(path).status_code in (404, 422)


def test_chembl_route_accepts_a_real_id(monkeypatch):
    async def fake(self, path, params=None):
        return {"path": path}

    monkeypatch.setattr("biotarget.clients.chembl.ChEMBLClient._get_json", fake)
    with TestClient(app) as client:
        assert client.get("/api/v1/chembl/targets/CHEMBL203").json() == {"path": "target/CHEMBL203.json"}
