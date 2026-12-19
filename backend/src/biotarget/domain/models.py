from __future__ import annotations

from datetime import datetime, timezone
from pydantic import BaseModel, Field


class DataSourceScore(BaseModel):
    source_id: str
    score: float = Field(ge=0, le=1)


class TargetSummary(BaseModel):
    ensembl_id: str
    approved_symbol: str | None = None
    approved_name: str | None = None
    biotype: str | None = None


class DiseaseSummary(BaseModel):
    disease_id: str
    name: str | None = None


class AssociationRecord(BaseModel):
    target: TargetSummary
    disease: DiseaseSummary
    association_score: float = Field(ge=0, le=1)
    datasource_scores: list[DataSourceScore] = Field(default_factory=list)
    source: str = "Open Targets Platform"
    source_url: str
    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class PrioritisationResult(BaseModel):
    target: TargetSummary
    disease: DiseaseSummary
    association_score: float
    evidence_coverage: float
    priority_score: float
    components: dict[str, float]
    interpretation: str
