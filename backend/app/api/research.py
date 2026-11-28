"""Research workspace, domain taxonomy and curriculum coverage audit."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..core.security import current_user
from ..db import get_db
from ..models import ResearchIdea, ResearchNote, UniversityUnit, User
from ..schemas import IdeaRequest, NoteRequest

router = APIRouter(prefix="/api/research", tags=["research"])

DOMAINS = [
    ("Mathematics for AI Research", ["logic", "linear algebra", "calculus", "probability", "optimization", "information theory", "discrete"]),
    ("Computer Science and Software Engineering", ["programming", "shell", "testing", "profiling", "vectorization", "experiment tracking", "reproducible"]),
    ("Machine Learning", ["supervised", "bias variance", "regularization", "cross-validation", "gradient descent", "kernel", "clustering", "decision tree"]),
    ("Deep Learning", ["neural network", "backpropagation", "transformer", "attention", "activation", "normalization", "diffusion", "convolution"]),
    ("Generative AI and LLMs", ["token", "language model", "perplexity", "lora", "quantization", "inference", "kv cache", "speculative"]),
    ("Reinforcement Learning", ["bandit", "mdp", "bellman", "q-learning", "sarsa", "td learning", "ppo", "value iteration", "policy gradient"]),
    ("Computer Vision", ["image", "vision", "convolution", "detection", "segmentation", "nerf"]),
    ("Speech Audio and Multimodal", ["audio", "speech", "spectrogram", "multimodal", "mel ", "fourier"]),
    ("AI Agents and Autonomous Systems", ["agent", "tool use", "planning", "trajectory", "browser", "memory system", "multi-agent"]),
    ("Evaluation Science and Reliability", ["evaluation", "benchmark", "judge", "calibration", "reliability", "contamination", "statistical", "confidence"]),
    ("GPU Programming and AI Infrastructure", ["gpu", "cuda", "distributed", "parallel", "memory", "kernel", "nccl", "serving"]),
    ("Advanced Research Specializations", ["interpretability", "alignment", "safety", "causal", "world model", "scientific", "mechanistic"]),
]


@router.get("/domains")
def domains(db: Session = Depends(get_db)):
    units = db.query(UniversityUnit).all()
    lowered = [(u.title + " " + u.content_markdown).lower() for u in units]
    return [
        {
            "name": name,
            "unit_count": sum(any(k in text for k in keywords) for text in lowered),
            "keywords": keywords,
        }
        for name, keywords in DOMAINS
    ]


@router.get("/coverage-audit")
def coverage_audit(db: Session = Depends(get_db)):
    units = db.query(UniversityUnit).all()
    checks = ["code", "experiment", "references", "derivation_steps", "prerequisites", "assessment"]
    rows = []
    for u in units:
        s = u.structured or {}
        missing = []
        if not s.get("code"): missing.append("code")
        if not s.get("experiment"): missing.append("experiment")
        if not s.get("references"): missing.append("references")
        if not s.get("derivation_steps"): missing.append("derivation")
        if not u.prerequisites: missing.append("prerequisites")
        if not u.assessment: missing.append("assessment")
        rows.append({
            "id": u.id, "title": u.title, "track": u.track, "module": u.module,
            "word_count": len(u.content_markdown.split()),
            "missing": missing,
            "quality_score": round((len(checks) - len(missing)) / len(checks), 2),
        })
    rows.sort(key=lambda r: (r["quality_score"], r["word_count"]))
    return {
        "total_units": len(rows),
        "average_quality": round(sum(r["quality_score"] for r in rows) / len(rows), 3) if rows else 0,
        "units": rows,
    }


@router.get("/notes")
def list_notes(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(ResearchNote).filter(ResearchNote.user_id == user.id).order_by(ResearchNote.created_at.desc()).all()
    return [{"id": r.id, "title": r.title, "content": r.content, "unit_id": r.unit_id, "paper_id": r.paper_id, "tags": r.tags, "created_at": r.created_at.isoformat()} for r in rows]


@router.post("/notes")
def create_note(req: NoteRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    row = ResearchNote(user_id=user.id, **req.model_dump())
    db.add(row); db.commit(); db.refresh(row)
    return {"id": row.id, "title": row.title}


@router.delete("/notes/{note_id}")
def delete_note(note_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    row = db.get(ResearchNote, note_id)
    if row is None or row.user_id != user.id:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(row); db.commit()
    return {"ok": True}


@router.get("/ideas")
def list_ideas(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(ResearchIdea).filter(ResearchIdea.user_id == user.id).order_by(ResearchIdea.created_at.desc()).all()
    return [{"id": r.id, "title": r.title, "problem": r.problem, "gap": r.gap, "hypothesis": r.hypothesis, "experiments": r.experiments, "contribution": r.contribution, "status": r.status} for r in rows]


@router.post("/ideas")
def create_idea(req: IdeaRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    row = ResearchIdea(user_id=user.id, **req.model_dump())
    db.add(row); db.commit(); db.refresh(row)
    return {"id": row.id, "title": row.title}


@router.put("/ideas/{idea_id}")
def update_idea(idea_id: str, status: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    row = db.get(ResearchIdea, idea_id)
    if row is None or row.user_id != user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
    row.status = status
    db.commit()
    return {"ok": True, "status": status}
