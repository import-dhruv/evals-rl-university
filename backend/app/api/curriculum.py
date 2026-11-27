"""Curriculum browsing endpoints. Hidden tests are never serialised."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Exercise, Lesson, Module, Track

router = APIRouter(prefix="/api/curriculum", tags=["curriculum"])


def lesson_summary(lesson: Lesson) -> dict:
    return {
        "id": lesson.id,
        "slug": lesson.slug,
        "title": lesson.title,
        "order_index": lesson.order_index,
        "visual_type": lesson.visual_type,
        "estimated_minutes": lesson.estimated_minutes,
        "status": lesson.status,
        "has_exercise": bool(lesson.exercises),
    }


@router.get("/tracks")
def list_tracks(db: Session = Depends(get_db)):
    tracks = db.query(Track).order_by(Track.order_index).all()
    return [
        {
            "id": t.id,
            "slug": t.slug,
            "title": t.title,
            "description": t.description,
            "color": t.color,
            "modules": [
                {
                    "id": m.id,
                    "slug": m.slug,
                    "title": m.title,
                    "order_index": m.order_index,
                    "status": m.status,
                    "description": m.description,
                    "lessons": [lesson_summary(l) for l in sorted(m.lessons, key=lambda x: x.order_index)],
                }
                for m in sorted(t.modules, key=lambda x: x.order_index)
            ],
        }
        for t in tracks
    ]


@router.get("/tracks/{slug}")
def get_track(slug: str, db: Session = Depends(get_db)):
    tracks = list_tracks(db)
    match = next((t for t in tracks if t["slug"] == slug), None)
    if match is None:
        raise HTTPException(status_code=404, detail="Track not found")
    return match


@router.get("/lessons/{lesson_id}")
def get_lesson(lesson_id: str, db: Session = Depends(get_db)):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    exercise = db.query(Exercise).filter(Exercise.lesson_id == lesson.id).first()
    return {
        "id": lesson.id,
        "slug": lesson.slug,
        "title": lesson.title,
        "content_markdown": lesson.content_markdown,
        "visual_type": lesson.visual_type,
        "prerequisites": lesson.prerequisites,
        "estimated_minutes": lesson.estimated_minutes,
        "status": lesson.status,
        "module": {"id": lesson.module.id, "title": lesson.module.title, "track": lesson.module.track.slug},
        "exercise": (
            {
                "id": exercise.id,
                "slug": exercise.slug,
                "title": exercise.title,
                "prompt": exercise.prompt,
                "starter_code": exercise.starter_code,
                "function_name": exercise.function_name,
                "hints": exercise.hints,
                "difficulty": exercise.difficulty,
                "test_count": len(exercise.hidden_tests),
            }
            if exercise
            else None
        ),
    }


@router.get("/exercises/{exercise_id}")
def get_exercise(exercise_id: str, db: Session = Depends(get_db)):
    exercise = db.get(Exercise, exercise_id)
    if exercise is None:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return {
        "id": exercise.id,
        "title": exercise.title,
        "prompt": exercise.prompt,
        "starter_code": exercise.starter_code,
        "function_name": exercise.function_name,
        "hints": exercise.hints,
        "difficulty": exercise.difficulty,
        "test_count": len(exercise.hidden_tests),
    }
