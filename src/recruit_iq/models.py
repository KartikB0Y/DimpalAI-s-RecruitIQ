"""Typed data contracts (Pydantic v2) shared across every pipeline stage.

These make the pipeline testable and make explainability *structural*: every
feature and subscore that appears in a candidate's reasoning is a named field here.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

# ── Raw / normalized candidate views ──────────────────────────────────────────


class Experience(BaseModel):
    company: str
    title: str
    start_date: str | None = None
    end_date: str | None = None
    duration_months: int = 0
    is_current: bool = False
    industry: str | None = None
    company_size: str | None = None
    description: str = ""


class Skill(BaseModel):
    name: str
    proficiency: str | None = None  # beginner|intermediate|advanced|expert
    endorsements: int = 0
    duration_months: int = 0


class CandidateProfile(BaseModel):
    """A normalized candidate, ready for feature engineering."""

    candidate_id: str
    headline: str | None = None
    summary: str | None = None
    location: str | None = None
    country: str | None = None
    years_of_experience: float = 0.0
    current_title: str | None = None
    current_company: str | None = None
    career_history: list[Experience] = Field(default_factory=list)
    skills: list[Skill] = Field(default_factory=list)
    signals: dict = Field(default_factory=dict)  # raw redrob_signals
    profile_passage: str = ""  # NL passage built from real fields, for embedding


# ── Engineered features (the backbone of explainability) ──────────────────────


class FeatureVector(BaseModel):
    candidate_id: str
    verified_skill_coverage: float = 0.0
    relevant_years: float = 0.0
    seniority_fit: float = 0.0
    career_semantic_fit: float = 0.0
    product_vs_services: float = 0.0
    domain_match: float = 0.0
    availability: float = 1.0
    engineering_proof: float = 0.0
    location_logistics: float = 0.0
    honeypot_flags: list[str] = Field(default_factory=list)

    @property
    def is_honeypot(self) -> bool:
        return len(self.honeypot_flags) > 0


# ── Parsed job description ─────────────────────────────────────────────────────


class RoleSpec(BaseModel):
    title: str
    must_have_skills: list[str] = Field(default_factory=list)
    nice_to_have_skills: list[str] = Field(default_factory=list)
    domains: list[str] = Field(default_factory=list)
    deal_breakers: list[str] = Field(default_factory=list)
    min_seniority: int = 5
    ideal_seniority: int = 7
    weights: dict[str, float] = Field(default_factory=dict)


# ── Scored output ──────────────────────────────────────────────────────────────


class ScoredCandidate(BaseModel):
    candidate_id: str
    fit_score: float
    subscores: dict[str, float] = Field(default_factory=dict)  # the numeric "why"
    reasoning: str = ""  # the narrated "why" (grounded, deterministic, non-LLM)
    concerns: list[str] = Field(default_factory=list)
