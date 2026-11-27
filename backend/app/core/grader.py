"""Orchestrates hidden-test grading and submission persistence."""
from __future__ import annotations

from typing import Any

from sqlalchemy.orm import Session

from ..models import Evidence, Exercise, Submission
from .sandbox import execute


def grade_and_store(db: Session, user_id: str, exercise: Exercise, code: str) -> dict[str, Any]:
    result = execute(code, tests=exercise.hidden_tests, function_name=exercise.function_name)
    passed = (
        not result["error"]
        and len(result["results"]) == len(exercise.hidden_tests)
        and all(t["passed"] for t in result["results"])
    )
    submission = Submission(
        user_id=user_id,
        exercise_id=exercise.id,
        code=code,
        passed=passed,
        results=result["results"],
        stdout=result["stdout"],
        error=result["error"],
    )
    db.add(submission)
    if passed:
        # One durable evidence record per exercise (idempotent across retries).
        existing = (
            db.query(Evidence)
            .filter(
                Evidence.user_id == user_id,
                Evidence.exercise_id == exercise.id,
                Evidence.kind == "test_pass",
            )
            .first()
        )
        if existing is None:
            db.add(
                Evidence(
                    user_id=user_id,
                    kind="test_pass",
                    lesson_id=exercise.lesson_id,
                    exercise_id=exercise.id,
                    payload={"title": exercise.title, "submission_id": submission.id},
                    weight=1.0,
                )
            )
    db.commit()
    return {
        "submission_id": submission.id,
        "passed": passed,
        "results": result["results"],
        "stdout": result["stdout"],
        "error": result["error"],
    }
