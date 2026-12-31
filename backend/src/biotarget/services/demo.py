from __future__ import annotations

from datetime import UTC, datetime

from biotarget.domain.models import (
    AssociationRecord,
    DataSourceScore,
    DiseaseSummary,
    TargetSummary,
)
from biotarget.repositories.graph_repository import GraphRepository


def load_synthetic_demo(repository: GraphRepository) -> int:
    disease = DiseaseSummary(disease_id="DEMO_DISEASE_001", name="Synthetic demo phenotype (not a real disease record)")
    now = datetime.now(UTC)
    samples = [
        ("DEMO_TARGET_A", "GENEA", 0.91, [("genetics_demo", 0.8), ("literature_demo", 0.7)]),
        ("DEMO_TARGET_B", "GENEB", 0.72, [("genetics_demo", 0.6)]),
        ("DEMO_TARGET_C", "GENEC", 0.53, [("literature_demo", 0.4)]),
    ]
    records = [AssociationRecord(target=TargetSummary(ensembl_id=gene_id, approved_symbol=symbol), disease=disease, association_score=score, datasource_scores=[DataSourceScore(source_id=source, score=value) for source, value in source_scores], source="BioTarget synthetic fixture", source_url="https://example.invalid/synthetic-fixture", retrieved_at=now) for gene_id, symbol, score, source_scores in samples]
    repository.upsert_associations(records)
    return len(records)
