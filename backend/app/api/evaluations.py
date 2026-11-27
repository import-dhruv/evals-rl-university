"""Evaluation engineering labs: metrics, significance, judges, benchmarks, preferences."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..db import get_db
from ..labs import judge as judge_lab
from ..labs import metrics, preferences, statistics
from ..labs.datasets import get_dataset, list_datasets, validate_dataset
from ..models import BenchmarkRun, Evidence, User
from ..schemas import BenchmarkRequest, CompareRequest, EvaluateRequest, JudgeBiasRequest, RewardHackRequest

router = APIRouter(prefix="/api/evals", tags=["evaluations"])


@router.get("/datasets")
def datasets():
    return list_datasets()


@router.get("/datasets/{slug}")
def dataset(slug: str):
    try:
        return get_dataset(slug)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.get("/datasets/{slug}/validate")
def validate(slug: str):
    try:
        return validate_dataset(slug)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/evaluate")
def evaluate(req: EvaluateRequest):
    if len(req.predicted) != len(req.reference):
        raise HTTPException(status_code=400, detail="predicted and reference must have equal length")
    result = {"n": len(req.reference), "accuracy": metrics.accuracy(req.predicted, req.reference)}
    if req.metric == "exact_match":
        result["exact_match"] = metrics.exact_match(req.predicted, req.reference, normalize=True)
    elif req.metric == "f1":
        labels = sorted(set(req.reference) | set(req.predicted))
        result["per_label"] = {
            label: metrics.precision_recall_f1(req.predicted, req.reference, label) for label in labels
        }
    elif req.metric == "report":
        result["report"] = metrics.classification_report(req.predicted, req.reference)
    else:
        raise HTTPException(status_code=400, detail="metric must be exact_match, f1, or report")
    return result


@router.post("/compare")
def compare(req: CompareRequest):
    if not (len(req.model_a) == len(req.model_b) == len(req.reference)):
        raise HTTPException(status_code=400, detail="all sequences must have equal length")
    return statistics.compare_models(req.model_a, req.model_b, req.reference)


@router.post("/judge/bias")
def judge_bias(req: JudgeBiasRequest):
    return judge_lab.simulate_judge_bias(
        n=req.n,
        position_bias=req.position_bias,
        verbosity_bias=req.verbosity_bias,
        self_preference=req.self_preference,
        seed=req.seed,
    )


@router.post("/benchmark/run", response_model=dict)
def run_benchmark(req: BenchmarkRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    if len(req.predictions) != len(req.references):
        raise HTTPException(status_code=400, detail="predictions and references must have equal length")
    per_case = [
        {
            "index": i,
            "prediction": p,
            "reference": r,
            "correct": int(" ".join(p.lower().split()) == " ".join(r.lower().split())),
        }
        for i, (p, r) in enumerate(zip(req.predictions, req.references))
    ]
    scores = {
        "exact_match": metrics.exact_match(req.predictions, req.references, normalize=True),
        "strict_accuracy": metrics.accuracy(req.predictions, req.references),
        "n": len(req.references),
    }
    if req.benchmark == "rubric":
        # Deterministic local rubric: length appropriateness + keyword coverage.
        rubric_scores = []
        for p, r in zip(req.predictions, req.references):
            keywords = set(w for w in r.lower().split() if len(w) > 3)
            coverage = len(keywords & set(p.lower().split())) / max(1, len(keywords))
            length_fit = min(len(p.split()), 40) / 40
            rubric_scores.append(round(0.7 * coverage + 0.3 * length_fit, 4))
        scores["rubric_mean"] = sum(rubric_scores) / len(rubric_scores)
    run = BenchmarkRun(
        user_id=user.id,
        benchmark=req.benchmark,
        dataset_version=req.dataset_version,
        config=req.config,
        scores=scores,
        per_case=per_case,
    )
    db.add(run)
    db.flush()
    db.add(Evidence(user_id=user.id, kind="benchmark", payload={"benchmark": req.benchmark, "run_id": run.id}))
    db.commit()
    return {"id": run.id, **scores, "per_case": per_case}


@router.get("/benchmarks")
def list_benchmarks(limit: int = 30, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = (
        db.query(BenchmarkRun)
        .filter_by(user_id=user.id)
        .order_by(BenchmarkRun.created_at.desc())
        .limit(min(limit, 100))
        .all()
    )
    return [
        {
            "id": r.id,
            "benchmark": r.benchmark,
            "dataset_version": r.dataset_version,
            "scores": r.scores,
            "created_at": r.created_at.isoformat(),
        }
        for r in rows
    ]


from ..schemas import DPORequest, PreferenceRequest  # noqa: E402


@router.post("/preferences/fit")
def fit_preferences(req: PreferenceRequest):
    return preferences.fit_bradley_terry(req.data, steps=req.steps, learning_rate=req.learning_rate, seed=req.seed)


@router.post("/preferences/hacking")
def hacking(req: RewardHackRequest):
    return preferences.reward_hacking_simulation(gap=req.gap, seed=req.seed)


@router.post("/dpo")
def dpo(req: DPORequest):
    return preferences.dpo_toy(
        preferred=req.preferred,
        dispreferred=req.dispreferred,
        beta=req.beta,
        steps=req.steps,
        learning_rate=req.learning_rate,
    )
