"""Test setup: isolated temporary database and seeded app."""
from __future__ import annotations

import os
from pathlib import Path

TEST_DB = Path("/tmp/opencode/evals-rl-university-test.db")
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB}"
os.environ["WORKER_MODE"] = "local"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.db import init_db  # noqa: E402
from app.main import app  # noqa: E402
from app.seed import seed_all  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def seeded_db():
    for suffix in ("", "-wal", "-shm"):
        Path(str(TEST_DB) + suffix).unlink(missing_ok=True)
    init_db()
    seed_all()


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def auth_headers(client):
    response = client.post(
        "/api/auth/register",
        json={"email": "test@example.com", "password": "test-password-123", "display_name": "Test Learner"},
    )
    if response.status_code == 409:
        response = client.post(
            "/api/auth/login",
            json={"email": "test@example.com", "password": "test-password-123"},
        )
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
