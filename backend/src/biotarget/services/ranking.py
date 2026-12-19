from __future__ import annotations

from typing import Any

from biotarget.domain.models import PrioritisationResult, TargetSummary, DiseaseSummary


def prioritise(rows: list[dict[str, Any]], weights: dict[str, float] | None = None) -> list[PrioritisationResult]:
    """A transparent evidence exploration heuristic, not a predictive clinical model."""
    configured = weights or {"association": 0.70, "evidence_coverage": 0.30}
    total_weight = sum(configured.values())
    if total_weight <= 0 or any(value < 0 for value in configured.values()):
        raise ValueError("Ranking weights must be non-negative and have a positive sum")
    normalised_weights = {key: value / total_weight for key, value in configured.items()}
    results: list[PrioritisationResult] = []
    for row in rows:
        sources = row.get("datasource_scores", [])
        coverage = min(len(sources) / 10.0, 1.0)
        association = float(row["association_score"])
        components = {"association": association * normalised_weights.get("association", 0.0), "evidence_coverage": coverage * normalised_weights.get("evidence_coverage", 0.0)}
        score = min(sum(components.values()), 1.0)
        results.append(PrioritisationResult(
            target=TargetSummary(ensembl_id=row["ensembl_id"], approved_symbol=row.get("approved_symbol"), approved_name=row.get("approved_name"), biotype=row.get("biotype")),
            disease=DiseaseSummary(disease_id=row["disease_id"], name=row.get("disease_name")),
            association_score=association, evidence_coverage=coverage, priority_score=score, components=components,
            interpretation="Exploratory ordering heuristic only; not a probability, causal estimate, or clinical recommendation.",
        ))
    return sorted(results, key=lambda item: item.priority_score, reverse=True)
