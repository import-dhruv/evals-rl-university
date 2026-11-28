"""Pydantic request/response schemas."""
from __future__ import annotations

import re
from typing import Any

from pydantic import BaseModel, Field, field_validator

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _validated_email(value: str) -> str:
    value = value.strip().lower()
    if not EMAIL_RE.match(value) or len(value) > 255:
        raise ValueError("invalid email address")
    return value


class RegisterRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)
    display_name: str = Field(min_length=1, max_length=120)

    @field_validator("email")
    @classmethod
    def check_email(cls, v: str) -> str:
        return _validated_email(v)


class LoginRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str

    @field_validator("email")
    @classmethod
    def check_email(cls, v: str) -> str:
        return _validated_email(v)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict[str, Any]


class RunCodeRequest(BaseModel):
    exercise_id: str
    code: str = Field(max_length=50_000)


class RunCodeResponse(BaseModel):
    submission_id: str
    passed: bool
    results: list[dict[str, Any]]
    stdout: str
    error: str


class ExplanationRequest(BaseModel):
    lesson_id: str
    text: str = Field(min_length=40, max_length=20_000)


class ExperimentRequest(BaseModel):
    algorithm: str
    config: dict[str, Any] = Field(default_factory=dict)
    seed: int = 0
    title: str = ""

    @field_validator("algorithm")
    @classmethod
    def algo_nonempty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("algorithm is required")
        return v


class VisualRequest(BaseModel):
    kind: str
    params: dict[str, Any] = Field(default_factory=dict)


class EvaluateRequest(BaseModel):
    dataset: str
    predicted: list[str]
    reference: list[str]
    metric: str = "exact_match"


class CompareRequest(BaseModel):
    dataset: str
    model_a: list[str]
    model_b: list[str]
    reference: list[str]


class JudgeBiasRequest(BaseModel):
    n: int = Field(default=200, ge=10, le=5000)
    position_bias: float = Field(default=0.0, ge=0.0, le=0.9)
    verbosity_bias: float = Field(default=0.0, ge=0.0, le=0.9)
    self_preference: float = Field(default=0.0, ge=0.0, le=0.9)
    seed: int = 0


class BenchmarkRequest(BaseModel):
    benchmark: str = "em"
    predictions: list[str]
    references: list[str]
    dataset_version: str = "v1"
    config: dict[str, Any] = Field(default_factory=dict)


class ReproductionUpdate(BaseModel):
    status: str = "not_started"
    notes: str = ""
    deviations: str = ""
    report_markdown: str = ""
    experiment_id: str | None = None


class ProjectProgressUpdate(BaseModel):
    milestone_index: int = Field(ge=0)
    status: str = "completed"
    evidence: str = ""
    notes: str = ""


class PreferenceRequest(BaseModel):
    data: list[dict[str, Any]]
    steps: int = Field(default=300, ge=1, le=5000)
    learning_rate: float = Field(default=0.05, gt=0)
    seed: int = 0


class NoteRequest(BaseModel):
    title: str = Field(min_length=1, max_length=240)
    content: str = Field(default="", max_length=50_000)
    unit_id: str | None = None
    paper_id: str | None = None
    tags: list[str] = Field(default_factory=list)


class IdeaRequest(BaseModel):
    title: str = Field(min_length=1, max_length=240)
    problem: str = ""
    gap: str = ""
    hypothesis: str = ""
    experiments: str = ""
    contribution: str = ""
    status: str = "idea"


class AssessmentSubmission(BaseModel):
    answers: list[str] = Field(min_length=1, max_length=20)


class TaskUpdate(BaseModel):
    status: str = Field(default="todo", pattern="^(todo|ready|learning|theory_completed|implementation_completed|assessment_passed|research_applied|mastered|in_progress|done|blocked)$")
    evidence: str = Field(default="", max_length=20_000)
    notes: str = Field(default="", max_length=20_000)


class RewardHackRequest(BaseModel):
    gap: float = Field(default=0.6, ge=0.0, le=0.95)
    seed: int = 0


class DPORequest(BaseModel):
    preferred: list[float]
    dispreferred: list[float]
    beta: float = Field(default=0.1, gt=0)
    steps: int = Field(default=200, ge=1, le=5000)
    learning_rate: float = Field(default=0.05, gt=0)
