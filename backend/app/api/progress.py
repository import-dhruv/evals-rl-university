"""Evidence ledger, competency map, dashboard and portfolio."""
from __future__ import annotations

from collections import Counter
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..db import get_db
from ..models import Evidence, Experiment, Lesson, ProjectProgress, Reproduction, Submission, User
from ..schemas import ExplanationRequest

router = APIRouter(prefix="/api/progress", tags=["progress"])

LEVELS = [
    "Beginner", "Foundational", "Practitioner", "Advanced Engineer",
    "Research Engineer", "Research Contributor",
]


def competency(evidence: list[Evidence], user: User) -> dict:
    kinds = Counter(e.kind for e in evidence)
    passed_exercise_ids = {e.exercise_id for e in evidence if e.kind == "test_pass" and e.exercise_id}
    passed_lessons = {e.lesson_id for e in evidence if e.kind == "test_pass" and e.lesson_id}
    explained_lessons = {e.lesson_id for e in evidence if e.kind == "explanation" and e.lesson_id}
    experiment_count = kinds["experiment"]
    benchmark_count = kinds["benchmark"]
    intermediate_projects = sum(
        1 for p in evidence if p.kind == "project" and (p.payload or {}).get("level") == "intermediate"
    )
    advanced_projects = sum(
        1 for p in evidence if p.kind == "project" and (p.payload or {}).get("level") == "advanced"
    )
    reproductions = kinds["reproduction"]
    original_work = kinds["original_contribution"]

    level_index = 0
    if passed_exercise_ids and passed_lessons & explained_lessons:
        level_index = 1
    if len(passed_exercise_ids) >= 3 and experiment_count >= 2 and benchmark_count >= 1:
        level_index = 2
    if len(passed_exercise_ids) >= 6 and experiment_count >= 5 and intermediate_projects >= 1:
        level_index = 3
    if reproductions >= 1 and advanced_projects >= 1 and experiment_count >= 10:
        level_index = 4
    if original_work >= 1 and reproductions >= 2:
        level_index = 5

    # Track breadth: exercises whose lessons belong to different tracks.
    return {
        "level": LEVELS[level_index],
        "level_index": level_index,
        "next_level": LEVELS[level_index + 1] if level_index + 1 < len(LEVELS) else None,
        "counts": {
            "passed_exercises": len(passed_exercise_ids),
            "explanations": len(explained_lessons),
            "experiments": experiment_count,
            "benchmarks": benchmark_count,
            "reproductions": reproductions,
            "intermediate_projects": intermediate_projects,
            "advanced_projects": advanced_projects,
            "original_contributions": original_work,
        },
        "gates": {
            "foundational": "1 passed exercise + explanation for its lesson",
            "practitioner": "3 passed exercises, 2 experiments, 1 benchmark run",
            "advanced": "6 passed exercises, 5 experiments, 1 intermediate project",
            "research_engineer": "1 reproduction report, 1 advanced project, 10 experiments",
            "research_contributor": "1 original contribution with report, 2 reproductions",
        },
    }


@router.get("/competency")
def get_competency(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(Evidence).filter(Evidence.user_id == user.id).all()
    return competency(rows, user)


@router.get("/evidence")
def list_evidence(limit: int = 100, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = (
        db.query(Evidence)
        .filter(Evidence.user_id == user.id)
        .order_by(Evidence.created_at.desc())
        .limit(min(limit, 300))
        .all()
    )
    return [
        {
            "id": e.id, "kind": e.kind, "lesson_id": e.lesson_id, "exercise_id": e.exercise_id,
            "experiment_id": e.experiment_id, "payload": e.payload, "created_at": e.created_at.isoformat(),
        }
        for e in rows
    ]


@router.post("/explanation")
def add_explanation(req: ExplanationRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    lesson = db.get(Lesson, req.lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    existing = (
        db.query(Evidence)
        .filter(
            Evidence.user_id == user.id,
            Evidence.kind == "explanation",
            Evidence.lesson_id == req.lesson_id,
        )
        .first()
    )
    if existing:
        existing.payload = {"text": req.text}
    else:
        db.add(
            Evidence(
                user_id=user.id,
                kind="explanation",
                lesson_id=req.lesson_id,
                payload={"text": req.text},
                weight=1.0,
            )
        )
    db.commit()
    return {"ok": True}


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db), user: User = Depends(current_user)):
    evidence = db.query(Evidence).filter(Evidence.user_id == user.id).all()
    recent_experiments = (
        db.query(Experiment)
        .filter(Experiment.user_id == user.id)
        .order_by(Experiment.created_at.desc())
        .limit(5)
        .all()
    )
    passed_ids = {e.exercise_id for e in evidence if e.kind == "test_pass"}
    submissions = db.query(Submission).filter(Submission.user_id == user.id).all()
    return {
        "user": {"display_name": user.display_name, "email": user.email},
        "competency": competency(evidence, user),
        "stats": {
            "lessons_with_explanation": len({e.lesson_id for e in evidence if e.kind == "explanation"}),
            "passed_exercises": len(passed_ids),
            "submission_attempts": len(submissions),
            "experiments": sum(1 for e in evidence if e.kind == "experiment"),
            "benchmarks": sum(1 for e in evidence if e.kind == "benchmark"),
            "reproductions": db.query(Reproduction).filter(Reproduction.user_id == user.id).count(),
            "project_milestones": db.query(ProjectProgress).filter(ProjectProgress.user_id == user.id).count(),
        },
        "recent_experiments": [
            {"id": e.id, "algorithm": e.algorithm, "seed": e.seed, "created_at": e.created_at.isoformat()}
            for e in recent_experiments
        ],
        "recent_evidence": [
            {"kind": e.kind, "created_at": e.created_at.isoformat()} for e in evidence[-5:]
        ],
    }


@router.get("/portfolio")
def portfolio(db: Session = Depends(get_db), user: User = Depends(current_user)):
    evidence = db.query(Evidence).filter(Evidence.user_id == user.id).all()
    experiments = db.query(Experiment).filter(Experiment.user_id == user.id).all()
    reproductions = db.query(Reproduction).filter(Reproduction.user_id == user.id).all()
    lines = [
        f"# Research Portfolio — {user.display_name}",
        "",
        f"**Competency level:** {competency(evidence, user)['level']}",
        "",
        "## Evidence ledger",
        "",
    ]
    for e in sorted(evidence, key=lambda x: x.created_at):
        lines.append(f"- `{e.kind}` — {e.created_at.strftime('%Y-%m-%d')} — {e.payload}")
    lines += ["", "## Experiments", ""]
    for x in experiments:
        lines.append(f"- **{x.algorithm}** (seed {x.seed}) — metrics: {x.metrics}")
    lines += ["", "## Reproductions", ""]
    for r in reproductions:
        lines.append(f"- Paper {r.paper_id}: {r.status} — deviations: {r.deviations[:200]}")
    lines += ["", "## Written explanations", ""]
    for e in evidence:
        if e.kind == "explanation":
            lesson = db.get(Lesson, e.lesson_id or "")
            lines.append(f"### {lesson.title if lesson else e.lesson_id}")
            lines.append(str((e.payload or {}).get("text", "")))
            lines.append("")
    return {"markdown": "\n".join(lines), "evidence_count": len(evidence)}
