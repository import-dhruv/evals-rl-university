"""End-to-end API workflow: register -> lesson -> tests -> experiment -> evidence -> portfolio."""
from __future__ import annotations

from app.db import SessionLocal
from app.models import Exercise, Lesson


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"


def test_auth_required(client):
    assert client.get("/api/progress/dashboard").status_code == 401


def test_curriculum_and_hidden_tests(client, auth_headers):
    tracks = client.get("/api/curriculum/tracks").json()
    assert len(tracks) >= 3
    lessons = [l for t in tracks for m in t["modules"] for l in m["lessons"]]
    assert len(lessons) >= 15
    lesson_ids = [l["id"] for l in lessons]
    lesson = client.get(f"/api/curriculum/lessons/{lesson_ids[0]}").json()
    assert "##" in lesson["content_markdown"]  # every lesson has structured sections
    if lesson["exercise"]:
        assert "hidden_tests" not in lesson["exercise"]
        assert "reference_solution" not in lesson["exercise"]


def test_full_learning_workflow(client, auth_headers):
    db = SessionLocal()
    lesson = db.query(Lesson).filter(Lesson.slug == "metrics-from-scratch").first()
    exercise = db.query(Exercise).filter(Exercise.lesson_id == lesson.id).first()
    solution = exercise.reference_solution
    db.close()

    run = client.post(
        f"/api/execution/exercise/{exercise.id}",
        json={"exercise_id": exercise.id, "code": solution},
        headers=auth_headers,
    )
    assert run.status_code == 200, run.text
    assert run.json()["passed"] is True, run.json()

    explanation = client.post(
        "/api/progress/explanation",
        json={"lesson_id": lesson.id, "text": "Precision measures false positives while recall measures false negatives; F1 balances them harmonically."},
        headers=auth_headers,
    )
    assert explanation.status_code == 200

    exp = client.post(
        "/api/experiments/",
        json={"algorithm": "q_learning", "config": {"n_episodes": 50}, "seed": 7, "title": "Workflow test"},
        headers=auth_headers,
    )
    assert exp.status_code == 200, exp.text
    body = exp.json()
    assert body["seed"] == 7 and body["metrics"]["final_window_reward"] > -1

    evidence = client.get("/api/progress/evidence", headers=auth_headers).json()
    kinds = {e["kind"] for e in evidence}
    assert {"test_pass", "explanation", "experiment"}.issubset(kinds)

    comp = client.get("/api/progress/competency", headers=auth_headers).json()
    assert comp["level_index"] >= 1

    portfolio = client.get("/api/progress/portfolio", headers=auth_headers).json()
    assert "Research Portfolio" in portfolio["markdown"]
    assert portfolio["evidence_count"] >= 3


def test_eval_and_benchmark_endpoints(client, auth_headers):
    datasets = client.get("/api/evals/datasets").json()
    assert any(d["slug"] == "qa10" for d in datasets)
    validation = client.get("/api/evals/datasets/sentiment20/validate").json()
    assert validation["valid"] is True
    comparison = client.post(
        "/api/evals/compare",
        json={"dataset": "qa10", "model_a": ["56", "wrong", "2x"], "model_b": ["wrong", "wrong", "wrong"], "reference": ["56", "Paris", "2x"]},
    ).json()
    assert comparison["accuracy_a"] > comparison["accuracy_b"]
    assert 0 <= comparison["mcnemar"]["p_value"] <= 1

    bench = client.post(
        "/api/evals/benchmark/run",
        json={"benchmark": "em", "predictions": ["56", "Paris"], "references": ["56", "Paris"], "config": {"seed": 1}},
        headers=auth_headers,
    )
    assert bench.status_code == 200 and bench.json()["exact_match"] == 1.0


def test_papers_and_projects(client, auth_headers):
    papers = client.get("/api/papers/").json()
    assert len(papers) >= 20
    assert all(p["arxiv_id"] and p["official_url"] for p in papers)
    found = client.get("/api/papers/?q=DPO").json()
    assert any("Direct Preference Optimization" in p["title"] for p in found)
    projects = client.get("/api/projects/").json()
    assert len(projects) >= 30
    workspace = client.put(
        f"/api/papers/{papers[0]['id']}/reproduction",
        json={"status": "in_progress", "notes": "Reading equations", "report_markdown": ""},
        headers=auth_headers,
    )
    assert workspace.status_code == 200
