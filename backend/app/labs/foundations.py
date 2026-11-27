"""Probability, optimisation and Markov-chain labs with real computations."""
from __future__ import annotations

import math
import random
from typing import Any

import numpy as np


def monte_carlo_expectation(n: int, seed: int, distribution: str = "uniform") -> dict[str, Any]:
    n = int(min(max(n, 100), 200_000))
    rng = np.random.default_rng(seed)
    if distribution == "normal":
        x = rng.normal(2.0, 1.5, n)
        analytic = 2.0
        analytic_var = 1.5 ** 2
    elif distribution == "exponential":
        x = rng.exponential(2.0, n)
        analytic = 2.0
        analytic_var = 4.0
    else:
        x = rng.integers(1, 7, n).astype(float)  # fair die
        analytic = 3.5
        analytic_var = 35.0 / 12.0
    running = np.cumsum(x) / np.arange(1, n + 1)
    stride = max(1, n // 200)
    return {
        "estimate": float(x.mean()),
        "analytic": analytic,
        "variance_estimate": float(x.var()),
        "analytic_variance": analytic_var,
        "running_mean": running[::stride].tolist(),
        "n": n,
    }


def gradient_descent(
    func: str = "quadratic", lr: float = 0.1, steps: int = 60, start: float = 4.0, seed: int = 0
) -> dict[str, Any]:
    """Minimise a 1-D objective with explicit gradients and record the path."""
    steps = int(min(max(steps, 1), 500))
    x = float(start)
    path: list[dict[str, float]] = []

    def value_and_grad(v: float) -> tuple[float, float]:
        if func == "quartic":
            return v ** 4 - 8 * v ** 2 + 3, 4 * v ** 3 - 16 * v
        if func == "sine":
            return math.sin(v) + 0.1 * v ** 2, math.cos(v) + 0.2 * v
        return (v - 2) ** 2, 2 * (v - 2)  # quadratic minimum at 2

    for step in range(steps):
        fx, grad = value_and_grad(x)
        path.append({"step": step, "x": x, "value": fx, "gradient": grad})
        x -= lr * grad
    fx, grad = value_and_grad(x)
    path.append({"step": steps, "x": x, "value": fx, "gradient": grad})
    return {"function": func, "learning_rate": lr, "steps": steps, "path": path, "final_x": x, "final_value": fx}


def markov_chain(
    n_steps: int = 40, seed: int = 0, transition: list[list[float]] | None = None
) -> dict[str, Any]:
    """Simulate a finite-state Markov chain and compare with its stationary distribution."""
    P = np.array(transition or [[0.9, 0.1], [0.2, 0.8]], dtype=float)
    if not np.allclose(P.sum(axis=1), 1.0):
        raise ValueError("each transition row must sum to 1")
    vals, vecs = np.linalg.eig(P.T)
    idx = int(np.argmin(np.abs(vals - 1.0)))
    stationary = np.real(vecs[:, idx])
    stationary = stationary / stationary.sum()
    rng = np.random.default_rng(seed)
    state = 0
    counts = np.zeros(P.shape[0])
    trajectory = [state]
    for _ in range(int(min(max(n_steps, 1), 2000))):
        state = int(rng.choice(len(P), p=P[state]))
        counts[state] += 1
        trajectory.append(state)
    empirical = counts / counts.sum()
    return {
        "transition": P.tolist(),
        "stationary": stationary.tolist(),
        "empirical": empirical.tolist(),
        "trajectory": trajectory,
        "n_steps": n_steps,
    }
