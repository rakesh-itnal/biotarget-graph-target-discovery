from biotarget.services.normalizer import normalise_disease_targets


def test_normalise_current_opentargets_shape():
    payload={"disease":{"id":"MONDO_0004979","name":"Cystic fibrosis","associatedTargets":{"count":1,"rows":[{"target":{"id":"ENSG00000001626","approvedSymbol":"CFTR"},"score":0.83,"datasourceScores":[{"id":"genetics","score":0.7}]}]}}}
    records,count=normalise_disease_targets(payload,"MONDO_0004979","https://api.platform.opentargets.org/graphql")
    assert count==1
    assert records[0].target.approved_symbol=="CFTR"
    assert records[0].association_score==0.83
    assert records[0].datasource_scores[0].source_id=="genetics"
