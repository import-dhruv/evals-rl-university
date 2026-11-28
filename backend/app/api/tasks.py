"""RL engineer / researcher task board with evidence-backed completion."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from ..core.security import current_user, optional_user
from ..db import get_db
from ..models import Evidence, Task, TaskProgress, User
from ..schemas import TaskUpdate

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


def task_dto(task: Task, progress: TaskProgress | None = None) -> dict:
    return {
        "id": task.id, "title": task.title, "category": task.category,
        "role": task.role, "level": task.level, "description": task.description,
        "deliverable": task.deliverable,
        "status": progress.status if progress else "todo",
        "evidence": progress.evidence if progress else "",
        "notes": progress.notes if progress else "",
        "updated_at": progress.updated_at.isoformat() if progress else None,
    }


@router.get("/")
def list_tasks(
    role: str = "", category: str = "", level: str = "", q: str = "",
    limit: int = 100, offset: int = 0,
    db: Session = Depends(get_db), user: User | None = Depends(optional_user),
):
    query = db.query(Task)
    if role:
        query = query.filter(Task.role == role)
    if category:
        query = query.filter(Task.category == category)
    if level:
        query = query.filter(Task.level == level)
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(
            or_(func.lower(Task.title).like(like), func.lower(Task.description).like(like))
        )
    total = query.count()
    limit = max(1, min(limit, 500))
    offset = max(0, offset)
    tasks = query.order_by(Task.title).offset(offset).limit(limit).all()
    progress = {}
    if user:
        for row in db.query(TaskProgress).filter(TaskProgress.user_id == user.id).all():
            progress[row.task_id] = row
    return {
        "items": [task_dto(t, progress.get(t.id)) for t in tasks],
        "total": total, "limit": limit, "offset": offset,
    }


@router.get("/progress")
def task_progress_summary(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(TaskProgress).filter(TaskProgress.user_id == user.id).all()
    by_status: dict[str, int] = {}
    by_role: dict[str, int] = {"engineer": 0, "researcher": 0}
    for row in rows:
        by_status[row.status] = by_status.get(row.status, 0) + 1
        task = db.get(Task, row.task_id)
        if task and row.status == "done":
            by_role[task.role] = by_role.get(task.role, 0) + 1
    return {"statuses": by_status, "done_by_role": by_role, "tracked": len(rows)}


@router.get("/categories")
def task_categories(db: Session = Depends(get_db)):
    rows = db.query(Task.category).distinct().order_by(Task.category).all()
    return [row[0] for row in rows]


@router.get("/plan")
def task_plan(hours_per_day: float = 2.0, db: Session = Depends(get_db), user: User = Depends(current_user)):
    hours_per_day = min(max(hours_per_day, 0.5), 8.0)
    rows = db.query(Task).order_by(Task.level, Task.category, Task.title).all()
    progress = {r.task_id: r.status for r in db.query(TaskProgress).filter(TaskProgress.user_id == user.id).all()}
    order = {"beginner": 0, "intermediate": 1, "advanced": 2, "research-grade": 3}
    pending = sorted(rows, key=lambda t: (order.get(t.level, 9), t.category, t.title))
    pending = [t for t in pending if progress.get(t.id, "todo") in {"todo", "ready"}]
    per_day = max(1, int(hours_per_day * 2))
    return {
        "hours_per_day": hours_per_day,
        "assumption": "Each task is estimated at roughly 30 minutes; adjust hours_per_day to change load.",
        "daily": [task_dto(t, None) for t in pending[:per_day]],
        "weekly": [task_dto(t, None) for t in pending[:per_day * 5]],
        "monthly": [task_dto(t, None) for t in pending[:per_day * 20]],
        "remaining": len(pending),
    }


@router.put("/{task_id}")
def update_task(task_id: str, req: TaskUpdate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if req.status == "done" and len(req.evidence.strip()) < 20:
        raise HTTPException(status_code=400, detail="Completing a task requires an evidence artifact or description of at least 20 characters")
    row = (
        db.query(TaskProgress)
        .filter(TaskProgress.user_id == user.id, TaskProgress.task_id == task_id)
        .first()
    )
    if row is None:
        row = TaskProgress(user_id=user.id, task_id=task_id)
        db.add(row)
    was_done = row.status == "done"
    row.status = req.status
    row.evidence = req.evidence
    row.notes = req.notes
    db.flush()
    if req.status == "done" and not was_done:
        db.add(
            Evidence(
                user_id=user.id, kind="task_completion",
                payload={"task_id": task.id, "title": task.title, "role": task.role, "category": task.category},
                weight=1.0,
            )
        )
    db.commit()
    return task_dto(task, row)
