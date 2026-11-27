"""Verified research paper database and reproduction workspace."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..db import get_db
from ..models import Evidence, Paper, Reproduction, User
from ..schemas import ReproductionUpdate

router = APIRouter(prefix="/api/papers", tags=["papers"])


def paper_dto(p: Paper) -> dict:
    return {
        "id": p.id, "arxiv_id": p.arxiv_id, "title": p.title, "authors": p.authors,
        "published": p.published, "updated": p.updated, "venue": p.venue, "abstract": p.abstract,
        "problem": p.problem, "motivation": p.motivation, "math_foundations": p.math_foundations,
        "methodology": p.methodology, "datasets": p.datasets, "results_summary": p.results_summary,
        "limitations": p.limitations, "followups": p.followups, "difficulty": p.difficulty,
        "track": p.track, "official_url": p.official_url, "pdf_url": p.pdf_url, "code_url": p.code_url,
        "repro_status": p.repro_status,
    }


@router.get("/")
def list_papers(q: str = "", track: str = "", difficulty: str = "", db: Session = Depends(get_db)):
    query = db.query(Paper)
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(
            or_(
                func.lower(Paper.title).like(like),
                func.lower(Paper.abstract).like(like),
                func.lower(Paper.problem).like(like),
            )
        )
    rows = query.order_by(Paper.published.desc()).all()
    if track:
        rows = [p for p in rows if p.track == track]
    if difficulty:
        rows = [p for p in rows if p.difficulty == difficulty]
    return [paper_dto(p) for p in rows]


@router.get("/{paper_id}")
def get_paper(paper_id: str, db: Session = Depends(get_db)):
    p = db.get(Paper, paper_id)
    if p is None:
        raise HTTPException(status_code=404, detail="Paper not found")
    return paper_dto(p)


@router.get("/{paper_id}/reproduction")
def get_reproduction(paper_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    row = (
        db.query(Reproduction)
        .filter(Reproduction.user_id == user.id, Reproduction.paper_id == paper_id)
        .first()
    )
    if row is None:
        return {"status": "not_started", "notes": "", "deviations": "", "report_markdown": "", "experiment_id": None}
    return {
        "id": row.id, "status": row.status, "notes": row.notes, "deviations": row.deviations,
        "report_markdown": row.report_markdown, "experiment_id": row.experiment_id,
    }


@router.put("/{paper_id}/reproduction")
def update_reproduction(
    paper_id: str, req: ReproductionUpdate, db: Session = Depends(get_db), user: User = Depends(current_user)
):
    paper = db.get(Paper, paper_id)
    if paper is None:
        raise HTTPException(status_code=404, detail="Paper not found")
    row = (
        db.query(Reproduction)
        .filter(Reproduction.user_id == user.id, Reproduction.paper_id == paper_id)
        .first()
    )
    if row is None:
        row = Reproduction(user_id=user.id, paper_id=paper_id)
        db.add(row)
    row.status = req.status
    row.notes = req.notes
    row.deviations = req.deviations
    row.report_markdown = req.report_markdown
    row.experiment_id = req.experiment_id
    db.flush()
    if req.status in ("reproduced", "deviation") and len(req.report_markdown) >= 200:
        existing = (
            db.query(Evidence)
            .filter(Evidence.user_id == user.id, Evidence.kind == "reproduction", Evidence.paper_id == paper_id)
            .first()
        )
        if existing is None:
            db.add(
                Evidence(
                    user_id=user.id, kind="reproduction", paper_id=paper_id,
                    payload={"status": req.status, "arxiv_id": paper.arxiv_id},
                )
            )
    paper.repro_status = req.status
    db.commit()
    return {"ok": True, "status": row.status}
