"""Deterministic visualisation data endpoints for interactive lesson figures."""
from __future__ import annotations

from typing import Any

import numpy as np
from fastapi import APIRouter, HTTPException

from ..labs import foundations, preferences, tabular_rl
from ..schemas import VisualRequest
from .experiments import run_algorithm

router = APIRouter(prefix="/api/visuals", tags=["visuals"])


def _tabular(params: dict[str, Any]) -> dict[str, Any]:
    algo = params.get("algorithm", "q_learning")
    return run_algorithm(algo, params, int(params.get("seed", 0)))


@router.post("/", response_model=dict)
def visual(req: VisualRequest):
    p = dict(req.params)
    kind = req.kind
    if kind == "q_heatmap":
        out = _tabular(p)
        art = out["artifacts"]
        return {"kind": kind, "grid": art.get("q_heatmap_max", []), "policy": art.get("policy", []), "series": out["series"]}
    if kind == "trajectory":
        out = _tabular(p)
        size = int(out["artifacts"].get("grid_size", 4))
        path = out["artifacts"].get("last_trajectory", [])
        return {"kind": kind, "size": size, "points": [{"x": s % size, "y": s // size} for s in path]}
    if kind == "policy_improvement":
        out = _tabular(p)
        snapshots = out["artifacts"].get("policy_snapshots", [])
        return {
            "kind": kind,
            "snapshots": [
                {str(int(k)): int(v) for k, v in zip(*np.unique(s, return_counts=True))}
                for s in snapshots
            ],
        }
    if kind == "gd_path":
        out = foundations.gradient_descent(
            func=p.get("func", "quartic"),
            lr=float(p.get("lr", 0.05)),
            steps=int(p.get("steps", 60)),
            start=float(p.get("start", 4.0)),
        )
        return {"kind": kind, "path": out["path"]}
    if kind == "ppo_clip":
        eps = float(p.get("epsilon", 0.2))
        ratios = np.linspace(0.4, 1.8, 80)
        adv = 1.0
        unclipped = ratios * adv
        clipped = np.clip(ratios, 1 - eps, 1 + eps) * adv
        objective = np.minimum(unclipped, clipped)
        return {
            "kind": kind,
            "series": [
                {"ratio": float(r), "unclipped": float(u), "clipped": float(c), "objective": float(o)}
                for r, u, c, o in zip(ratios, unclipped, clipped, objective)
            ],
        }
    if kind == "preference_curve":
        out = run_algorithm("bradley_terry", {}, int(p.get("seed", 0)))
        return {"kind": kind, "series": out["series"], "metrics": out["metrics"]}
    if kind == "dpo_shift":
        out = preferences.dpo_toy(
            preferred=p.get("preferred", [-1.0, -0.8, -1.2, -0.5, -0.9, -0.7, -1.1, -0.6]),
            dispreferred=p.get("dispreferred", [-2.0, -2.4, -1.8, -2.2, -2.6, -1.9, -2.1, -2.3]),
            beta=float(p.get("beta", 0.1)),
            steps=int(p.get("steps", 200)),
        )
        return {"kind": kind, "series": out["series"], "metrics": out["metrics"]}
    if kind == "bandit_curves":
        out = run_algorithm(p.get("algorithm", "epsilon_greedy"), p, int(p.get("seed", 0)))
        return {"kind": kind, "series": out["series"]}
    if kind == "reward_hacking":
        out = preferences.reward_hacking_simulation(gap=float(p.get("gap", 0.6)), seed=int(p.get("seed", 0)))
        return {"kind": kind, "series": out["series"], "metrics": out["metrics"]}
    raise HTTPException(status_code=400, detail=f"unknown visual kind: {kind}")
