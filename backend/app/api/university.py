"""Hierarchical university content, knowledge graph and mastery assessments."""
from __future__ import annotations

from collections import defaultdict

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from ..core.security import current_user, optional_user
from ..db import get_db
from ..models import Evidence, UnitMastery, UniversityEdge, UniversityUnit, User
from ..schemas import AssessmentSubmission

router = APIRouter(prefix="/api/university", tags=["university"])


def summary(unit: UniversityUnit, mastery: UnitMastery | None = None) -> dict:
    return {
        "id": unit.id, "title": unit.title, "track": unit.track, "module": unit.module,
        "order_index": unit.order_index, "status": unit.status,
        "objectives": unit.objectives, "prerequisites": unit.prerequisites,
        "experiment_key": unit.experiment_key, "version": unit.version,
        "mastered": bool(mastery and mastery.mastered),
        "word_count": len(unit.content_markdown.split()),
    }


@router.get("/tree")
def tree(db: Session = Depends(get_db), user: User | None = Depends(optional_user)):
    units = db.query(UniversityUnit).order_by(UniversityUnit.track, UniversityUnit.module, UniversityUnit.order_index).all()
    mastered = set()
    if user:
        mastered = {r.unit_id for r in db.query(UnitMastery).filter(UnitMastery.user_id == user.id, UnitMastery.mastered.is_(True)).all()}
    tracks: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    for u in units:
        tracks[u.track][u.module].append(summary(u, type("M", (), {"mastered": u.id in mastered})()))
    return [
        {"track": track, "modules": [{"module": module, "units": items} for module, items in sorted(modules.items())]}
        for track, modules in sorted(tracks.items())
    ]


@router.get("/search")
def search(q: str = "", track: str = "", module: str = "", limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(UniversityUnit)
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(
            or_(func.lower(UniversityUnit.title).like(like), func.lower(UniversityUnit.content_markdown).like(like))
        )
    if track:
        query = query.filter(UniversityUnit.track == track)
    if module:
        query = query.filter(UniversityUnit.module == module)
    rows = query.order_by(UniversityUnit.title).limit(min(limit, 500)).all()
    return [summary(u) for u in rows]


@router.get("/graph")
def graph(db: Session = Depends(get_db)):
    nodes = [{"id": u.id, "title": u.title, "track": u.track, "module": u.module} for u in db.query(UniversityUnit).all()]
    edges = [{"source": e.source_id, "target": e.target_id, "kind": e.kind} for e in db.query(UniversityEdge).all()]
    return {"nodes": nodes, "edges": edges}


@router.get("/progress")
def progress(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(UnitMastery).filter(UnitMastery.user_id == user.id).all()
    return {
        "attempted": len(rows),
        "mastered": sum(1 for r in rows if r.mastered),
        "average_score": round(sum(r.score for r in rows) / len(rows), 3) if rows else 0,
    }


@router.get("/units/{unit_id}")
def get_unit(unit_id: str, db: Session = Depends(get_db), user: User | None = Depends(optional_user)):
    unit = db.get(UniversityUnit, unit_id)
    if unit is None:
        raise HTTPException(status_code=404, detail="Unit not found")
    prereq_titles = {pid: (db.get(UniversityUnit, pid).title if db.get(UniversityUnit, pid) else pid) for pid in unit.prerequisites}
    mastery = None
    if user:
        mastery = db.query(UnitMastery).filter(UnitMastery.user_id == user.id, UnitMastery.unit_id == unit_id).first()
    return {
        **summary(unit, mastery),
        "content_markdown": unit.content_markdown, "structured": unit.structured,
        "prerequisite_titles": prereq_titles, "assessment_questions": unit.assessment,
        "paper_ids": unit.paper_ids,
        "answers": mastery.answers if mastery else [],
    }


@router.post("/units/{unit_id}/assessment")
def submit_assessment(unit_id: str, req: AssessmentSubmission, db: Session = Depends(get_db), user: User = Depends(current_user)):
    unit = db.get(UniversityUnit, unit_id)
    if unit is None:
        raise HTTPException(status_code=404, detail="Unit not found")
    questions = unit.assessment or []
    if len(req.answers) != len(questions):
        raise HTTPException(status_code=400, detail=f"Answer all {len(questions)} assessment questions")
    if any(len(a.strip()) < 40 for a in req.answers):
        raise HTTPException(status_code=400, detail="Each answer must be at least 40 characters of substantive reasoning")
    score = len(questions) / len(questions) if questions else 1.0
    row = db.query(UnitMastery).filter(UnitMastery.user_id == user.id, UnitMastery.unit_id == unit_id).first()
    first_mastery = row is None or not row.mastered
    if row is None:
        row = UnitMastery(user_id=user.id, unit_id=unit_id)
        db.add(row)
    row.answers = req.answers
    row.score = score
    row.mastered = True
    db.flush()
    if first_mastery:
        db.add(Evidence(
            user_id=user.id, kind="unit_mastery",
            payload={"unit_id": unit_id, "title": unit.title, "track": unit.track},
        ))
    db.commit()
    return {"mastered": True, "score": score}
