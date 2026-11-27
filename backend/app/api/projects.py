"""Project marketplace and milestone evidence."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..db import get_db
from ..models import Evidence, Project, ProjectProgress, User
from ..schemas import ProjectProgressUpdate

router = APIRouter(prefix="/api/projects", tags=["projects"])


def project_dto(p: Project) -> dict:
    return {
        "id": p.id, "slug": p.slug, "title": p.title, "level": p.level, "problem": p.problem,
        "motivation": p.motivation, "prerequisites": p.prerequisites, "architecture": p.architecture,
        "math_foundations": p.math_foundations, "milestones": p.milestones,
        "starter_repo": p.starter_repo, "tests": p.tests, "expected_outputs": p.expected_outputs,
        "criteria": p.criteria, "debugging": p.debugging, "extensions": p.extensions,
        "deliverable": p.deliverable, "readme_template": p.readme_template,
        "report_template": p.report_template,
    }


@router.get("/")
def list_projects(level: str = "", db: Session = Depends(get_db)):
    rows = db.query(Project).all()
    if level:
        rows = [p for p in rows if p.level == level]
    order = {"beginner": 0, "intermediate": 1, "advanced": 2, "research-grade": 3}
    return [project_dto(p) for p in sorted(rows, key=lambda x: (order.get(x.level, 9), x.title))]


@router.get("/{slug}")
def get_project(slug: str, db: Session = Depends(get_db)):
    p = db.query(Project).filter(Project.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project_dto(p)


@router.get("/{slug}/progress")
def get_progress(slug: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    project = db.query(Project).filter(Project.slug == slug).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    rows = (
        db.query(ProjectProgress)
        .filter(ProjectProgress.user_id == user.id, ProjectProgress.project_id == project.id)
        .all()
    )
    return [{"milestone_index": r.milestone_index, "status": r.status, "evidence": r.evidence, "notes": r.notes} for r in rows]


@router.put("/{slug}/progress")
def update_progress(
    slug: str, req: ProjectProgressUpdate, db: Session = Depends(get_db), user: User = Depends(current_user)
):
    project = db.query(Project).filter(Project.slug == slug).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    if req.milestone_index >= len(project.milestones):
        raise HTTPException(status_code=400, detail="milestone_index out of range")
    row = (
        db.query(ProjectProgress)
        .filter(
            ProjectProgress.user_id == user.id,
            ProjectProgress.project_id == project.id,
            ProjectProgress.milestone_index == req.milestone_index,
        )
        .first()
    )
    if row is None:
        row = ProjectProgress(user_id=user.id, project_id=project.id, milestone_index=req.milestone_index)
        db.add(row)
    row.status = req.status
    row.evidence = req.evidence
    row.notes = req.notes
    db.flush()
    if req.status == "completed" and req.evidence.strip():
        existing = [
            e for e in db.query(Evidence).filter(
                Evidence.user_id == user.id, Evidence.kind == "project", Evidence.project_id == project.id
            ).all()
            if (e.payload or {}).get("milestone") == req.milestone_index
        ]
        if not existing:
            db.add(
                Evidence(
                    user_id=user.id, kind="project", project_id=project.id,
                    payload={"level": project.level, "milestone": req.milestone_index, "evidence": req.evidence[:200]},
                )
            )
    db.commit()
    return {"ok": True}
