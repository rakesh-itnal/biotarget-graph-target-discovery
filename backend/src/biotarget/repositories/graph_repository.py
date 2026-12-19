from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from biotarget.domain.models import AssociationRecord

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS targets (
  ensembl_id TEXT PRIMARY KEY, approved_symbol TEXT, approved_name TEXT, biotype TEXT, updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS diseases (disease_id TEXT PRIMARY KEY, name TEXT, updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS associations (
  disease_id TEXT NOT NULL REFERENCES diseases(disease_id),
  ensembl_id TEXT NOT NULL REFERENCES targets(ensembl_id),
  association_score REAL NOT NULL CHECK(association_score >= 0 AND association_score <= 1),
  source TEXT NOT NULL, source_url TEXT NOT NULL, retrieved_at TEXT NOT NULL,
  datasource_scores_json TEXT NOT NULL, PRIMARY KEY(disease_id, ensembl_id, source)
);
CREATE INDEX IF NOT EXISTS idx_associations_disease_score ON associations(disease_id, association_score DESC);
"""


class GraphRepository:
    def __init__(self, database_path: Path) -> None:
        self.database_path = database_path
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialise()

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.database_path, timeout=15)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def initialise(self) -> None:
        with self.connect() as conn:
            conn.executescript(SCHEMA)

    def upsert_associations(self, records: list[AssociationRecord]) -> None:
        with self.connect() as conn:
            for item in records:
                conn.execute(
                    "INSERT INTO targets VALUES (?, ?, ?, ?, ?) ON CONFLICT(ensembl_id) DO UPDATE SET approved_symbol=excluded.approved_symbol, approved_name=excluded.approved_name, biotype=excluded.biotype, updated_at=excluded.updated_at",
                    (item.target.ensembl_id, item.target.approved_symbol, item.target.approved_name, item.target.biotype, item.retrieved_at.isoformat()),
                )
                conn.execute(
                    "INSERT INTO diseases VALUES (?, ?, ?) ON CONFLICT(disease_id) DO UPDATE SET name=excluded.name, updated_at=excluded.updated_at",
                    (item.disease.disease_id, item.disease.name, item.retrieved_at.isoformat()),
                )
                conn.execute(
                    "INSERT INTO associations VALUES (?, ?, ?, ?, ?, ?, ?) ON CONFLICT(disease_id, ensembl_id, source) DO UPDATE SET association_score=excluded.association_score, source_url=excluded.source_url, retrieved_at=excluded.retrieved_at, datasource_scores_json=excluded.datasource_scores_json",
                    (item.disease.disease_id, item.target.ensembl_id, item.association_score, item.source, item.source_url, item.retrieved_at.isoformat(), json.dumps([x.model_dump() for x in item.datasource_scores])),
                )

    def associations_for_disease(self, disease_id: str) -> list[dict[str, Any]]:
        with self.connect() as conn:
            rows = conn.execute("SELECT a.*, t.approved_symbol, t.approved_name, t.biotype, d.name AS disease_name FROM associations a JOIN targets t USING(ensembl_id) JOIN diseases d USING(disease_id) WHERE a.disease_id=? ORDER BY a.association_score DESC", (disease_id,)).fetchall()
        output = []
        for row in rows:
            item = dict(row)
            item["datasource_scores"] = json.loads(item.pop("datasource_scores_json"))
            output.append(item)
        return output

    def graph_for_disease(self, disease_id: str) -> dict[str, Any]:
        rows = self.associations_for_disease(disease_id)
        disease_name = rows[0]["disease_name"] if rows else None
        nodes = [{"id": disease_id, "kind": "disease", "label": disease_name or disease_id}]
        edges = []
        for row in rows:
            nodes.append({"id": row["ensembl_id"], "kind": "target", "label": row["approved_symbol"] or row["ensembl_id"], "name": row["approved_name"]})
            edges.append({"source": disease_id, "target": row["ensembl_id"], "kind": "ASSOCIATED_WITH", "score": row["association_score"], "source_name": row["source"], "source_url": row["source_url"], "retrieved_at": row["retrieved_at"], "datasource_scores": row["datasource_scores"]})
        return {"nodes": nodes, "edges": edges, "total_associations": len(edges), "disease_id": disease_id}
