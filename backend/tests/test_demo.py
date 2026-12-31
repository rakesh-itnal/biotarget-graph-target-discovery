from biotarget.services.demo import load_synthetic_demo


def test_demo_is_explicitly_synthetic(repository):
    assert load_synthetic_demo(repository)==3
    graph=repository.graph_for_disease("DEMO_DISEASE_001")
    assert graph["total_associations"]==3
    assert all(edge["source_name"]=="BioTarget synthetic fixture" for edge in graph["edges"])
