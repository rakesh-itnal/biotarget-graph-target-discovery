from __future__ import annotations

from typing import Any

import networkx as nx

from biotarget.repositories.graph_repository import GraphRepository


def graph_metrics(repository: GraphRepository, disease_id: str) -> dict[str, Any]:
    payload = repository.graph_for_disease(disease_id)
    graph: nx.Graph[str] = nx.Graph()
    for node in payload["nodes"]:
        graph.add_node(node["id"], kind=node["kind"], label=node["label"])
    for edge in payload["edges"]:
        graph.add_edge(edge["source"], edge["target"], score=edge["score"], kind=edge["kind"])
    degrees = dict(graph.degree())
    target_degrees = [value for node, value in degrees.items() if node != disease_id]
    return {"node_count": graph.number_of_nodes(), "edge_count": graph.number_of_edges(), "mean_target_degree": (sum(target_degrees) / len(target_degrees)) if target_degrees else 0.0, "connected": nx.is_connected(graph) if graph.number_of_nodes() else True}
