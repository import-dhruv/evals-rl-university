"""Experiment tracking endpoints."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..core.tasks import run_experiment_task
from ..db import get_db
from ..labs.registry import catalogue, run_algorithm
from ..models import Evidence, Experiment, User
from ..schemas import ExperimentRequest

router = APIRouter(prefix="/api/experiments", tags=["experiments"])


def experiment_dto(e: Experiment) -> dict:
    return {
        "id": e.id,
        "algorithm": e.algorithm,
        "title": e.title,
        "config": e.config,
        "seed": e.seed,
        "status": e.status,
        "metrics": e.metrics,
        "series": e.series,
        "artifacts": e.artifacts,
        "logs": e.logs,
        "duration_ms": round(e.duration_ms, 2),
        "created_at": e.created_at.isoformat(),
        "parent_id": e.parent_id,
    }


@router.get("/catalogue")
def algorithms():
    return catalogue()


@router.post("/", response_model=dict)
def create_experiment(req: ExperimentRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    try:
        result, duration = run_experiment_task(run_algorithm, req.algorithm, req.config, req.seed)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=500, detail=f"experiment failed: {exc}")
    exp = Experiment(
        user_id=user.id,
        algorithm=req.algorithm,
        title=req.title,
        config=req.config,
        seed=req.seed,
        metrics=result["metrics"],
        series=result["series"],
        artifacts=result["artifacts"],
        logs=f"Completed {req.algorithm} with seed {req.seed} in {duration:.1f} ms.",
        duration_ms=duration,
    )
    db.add(exp)
    db.flush()
    db.add(
        Evidence(
            user_id=user.id,
            kind="experiment",
            experiment_id=exp.id,
            payload={"algorithm": req.algorithm, "seed": req.seed},
            weight=1.0,
        )
    )
    db.commit()
    return experiment_dto(exp)


@router.get("/", response_model=list[dict])
def list_experiments(algorithm: str | None = None, limit: int = 50, db: Session = Depends(get_db), user: User = Depends(current_user)):
    query = db.query(Experiment).filter(Experiment.user_id == user.id)
    if algorithm:
        query = query.filter(Experiment.algorithm == algorithm)
    rows = query.order_by(Experiment.created_at.desc()).limit(min(limit, 200)).all()
    return [experiment_dto(r) for r in rows]


@router.get("/{experiment_id}", response_model=dict)
def get_experiment(experiment_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    exp = db.get(Experiment, experiment_id)
    if exp is None or exp.user_id != user.id:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return experiment_dto(exp)


@router.get("/compare/{a}/{b}", response_model=dict)
def compare_experiments(a: str, b: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    ea, eb = db.get(Experiment, a), db.get(Experiment, b)
    if ea is None or eb is None or ea.user_id != user.id or eb.user_id != user.id:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return {"a": experiment_dto(ea), "b": experiment_dto(eb)}


@router.delete("/{experiment_id}", response_model=dict)
def delete_experiment(experiment_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    exp = db.get(Experiment, experiment_id)
    if exp is None or exp.user_id != user.id:
        raise HTTPException(status_code=404, detail="Experiment not found")
    db.delete(exp)
    db.commit()
    return {"ok": True}
