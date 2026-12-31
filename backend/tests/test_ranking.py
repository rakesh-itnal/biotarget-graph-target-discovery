import pytest
from biotarget.services.ranking import prioritise


def test_ranking_is_transparent_and_ordered():
    rows=[{"ensembl_id":"B","disease_id":"D","association_score":0.5,"datasource_scores":[],"approved_symbol":"BETA"},{"ensembl_id":"A","disease_id":"D","association_score":0.9,"datasource_scores":[{"source_id":"a"},{"source_id":"b"}],"approved_symbol":"ALPHA"}]
    result=prioritise(rows)
    assert result[0].target.ensembl_id=="A"
    assert "not a probability" in result[0].interpretation
    assert result[0].components["association"]>0

def test_invalid_weight_config_raises():
    with pytest.raises(ValueError):
        prioritise([],{"association":0,"evidence_coverage":0})
