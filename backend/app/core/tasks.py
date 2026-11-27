"""Experiment runner boundary.

Local executor runs bounded NumPy labs in-process. Celery executor is the
wiring point for heavy GPU jobs; it is intentionally not enabled by default.
"""
from __future__ import annotations

import time
from typing import Any, Callable

from ..config import settings


def run_experiment_task(func: Callable[..., dict[str, Any]], *args: Any, **kwargs: Any) -> tuple[dict[str, Any], float]:
    started = time.perf_counter()
    if settings.worker_mode == "celery":  # pragma: no cover - deployment-specific
        try:
            from ..worker import celery_app

            result = celery_app.send_task("university.run_experiment", args=args, kwargs=kwargs).get(timeout=180)
        except Exception as exc:
            raise RuntimeError(f"Celery dispatch failed: {exc}") from exc
    else:
        result = func(*args, **kwargs)
    return result, (time.perf_counter() - started) * 1000
