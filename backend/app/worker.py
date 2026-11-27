"""Celery worker entrypoint for heavy experiments.

The local executor in core/tasks.py is the tested default. This module is the
deployment boundary: point WORKER_MODE=celery at it once Celery/Redis are
provisioned. Heavy GPU jobs belong here, never in a web request process.
"""
from __future__ import annotations

from celery import Celery

from .config import settings
from .labs.registry import run_algorithm

celery_app = Celery("university", broker=settings.celery_broker, backend=settings.celery_broker)


@celery_app.task(name="university.run_experiment")
def run_experiment(algorithm: str, config: dict, seed: int) -> dict:
    return run_algorithm(algorithm, config, seed)
