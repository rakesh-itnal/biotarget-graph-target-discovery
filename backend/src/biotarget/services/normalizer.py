from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from biotarget.domain.models import (
    AssociationRecord,
    DataSourceScore,
    DiseaseSummary,
    TargetSummary,
)


def normalise_disease_targets(payload: dict[str, Any], requested_disease_id: str, source_url: str) -> tuple[list[AssociationRecord], int]:
    disease = payload.get("disease") or {}
    disease_id = str(disease.get("id") or requested_disease_id)
    disease_summary = DiseaseSummary(disease_id=disease_id, name=disease.get("name"))
    association_block = disease.get("associatedTargets") or {}
    total_count = int(association_block.get("count") or 0)
    rows = association_block.get("rows") or []
    retrieved = datetime.now(UTC)
    output: list[AssociationRecord] = []
    for row in rows:
        target = row.get("target") or {}
        target_id = target.get("id")
        score = row.get("score")
        if not target_id or score is None:
            continue
        datasource_scores = [DataSourceScore(source_id=str(item["id"]), score=float(item["score"])) for item in row.get("datasourceScores", []) if item.get("id") is not None and item.get("score") is not None]
        output.append(AssociationRecord(
            target=TargetSummary(ensembl_id=str(target_id), approved_symbol=target.get("approvedSymbol")),
            disease=disease_summary, association_score=float(score), datasource_scores=datasource_scores, source="Open Targets Platform", source_url=source_url, retrieved_at=retrieved,
        ))
    return output, total_count
