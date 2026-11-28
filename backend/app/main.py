"""FastAPI application entrypoint."""
from __future__ import annotations

import logging
import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .config import settings
from .db import init_db
from .seed import seed_all

logging.basicConfig(level=getattr(logging, settings.log_level.upper(), logging.INFO))
logger = logging.getLogger("university")

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Interactive engineering university for AI evaluation, RL, and LLM post-training.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def unhandled_exception(request: Request, exc: Exception):  # pragma: no cover - safety net
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


@app.on_event("startup")
def startup() -> None:
    init_db()
    seed_all()


# Serverless runtimes may not fire ASGI startup events reliably on every cold
# start. Seed explicitly at import time when running on Vercel so the first
# request always finds a complete curriculum, paper and project database.
if os.environ.get("VERCEL"):
    startup()


@app.get("/api/health", tags=["system"])
def health():
    return {"status": "ok", "environment": settings.environment, "worker_mode": settings.worker_mode}


from .api import auth, curriculum, execution, experiments, evaluations, papers, progress, projects, research, tasks, university, visuals  # noqa: E402

for router in (
    auth.router,
    curriculum.router,
    execution.router,
    experiments.router,
    evaluations.router,
    papers.router,
    progress.router,
    projects.router,
    research.router,
    tasks.router,
    university.router,
    visuals.router,
):
    app.include_router(router)
