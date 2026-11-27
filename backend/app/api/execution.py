"""Sandboxed code exercise endpoints."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from ..core.grader import grade_and_store
from ..core.sandbox import SandboxError, execute
from ..db import get_db
from ..models import Exercise, Submission, User
from ..schemas import RunCodeRequest
from ..core.security import current_user

router = APIRouter(prefix="/api/execution", tags=["execution"])


class ScriptRequest(BaseModel):
    code: str = Field(max_length=50_000)


@router.post("/run", response_model=dict)
def run_script(req: ScriptRequest, user: User = Depends(current_user)):
    try:
        result = execute(req.code, timeout=8)
    except SandboxError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return result


@router.post("/exercise/{exercise_id}", response_model=dict)
def run_exercise(exercise_id: str, req: RunCodeRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    exercise = db.get(Exercise, exercise_id)
    if exercise is None:
        raise HTTPException(status_code=404, detail="Exercise not found")
    if req.exercise_id != exercise_id:
        raise HTTPException(status_code=400, detail="exercise_id mismatch")
    try:
        return grade_and_store(db, user.id, exercise, req.code)
    except SandboxError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/submissions", response_model=list[dict])
def my_submissions(limit: int = 30, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = (
        db.query(Submission)
        .filter_by(user_id=user.id)
        .order_by(Submission.created_at.desc())
        .limit(min(limit, 100))
        .all()
    )
    return [
        {
            "id": r.id,
            "exercise_id": r.exercise_id,
            "passed": r.passed,
            "results": r.results,
            "stdout": r.stdout[:1000],
            "error": r.error[:500],
            "created_at": r.created_at.isoformat(),
        }
        for r in rows
    ]
