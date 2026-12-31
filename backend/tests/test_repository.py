from datetime import UTC, datetime

from biotarget.domain.models import (
    AssociationRecord,
    DataSourceScore,
    DiseaseSummary,
    TargetSummary,
)


def test_upsert_and_graph(repository):
    item=AssociationRecord(target=TargetSummary(ensembl_id="ENSG_TEST",approved_symbol="TST"),disease=DiseaseSummary(disease_id="MONDO_TEST",name="Test condition"),association_score=0.8,datasource_scores=[DataSourceScore(source_id="genetics",score=0.7)],source_url="https://source.example",retrieved_at=datetime.now(UTC))
    repository.upsert_associations([item,item])
    rows=repository.associations_for_disease("MONDO_TEST")
    graph=repository.graph_for_disease("MONDO_TEST")
    assert len(rows)==1
    assert graph["total_associations"]==1
    assert graph["edges"][0]["source_url"]=="https://source.example"
