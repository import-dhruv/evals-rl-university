"""Preference learning: Bradley-Terry reward models, reward hacking, DPO toy lab."""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any

import numpy as np

from .datasets import get_dataset


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.lower())


def preference_features(data: list[dict[str, Any]]) -> tuple[np.ndarray, np.ndarray, list[str]]:
    vocab_counter: Counter[str] = Counter()
    for row in data:
        vocab_counter.update(_tokens(str(row.get("prompt", "")) + " " + str(row.get("chosen", ""))))
        vocab_counter.update(_tokens(str(row.get("prompt", "")) + " " + str(row.get("rejected", ""))))
    vocab = [w for w, _ in vocab_counter.most_common(40)]
    index = {w: i for i, w in enumerate(vocab)}

    def vec(text: str) -> np.ndarray:
        out = np.zeros(len(vocab))
        for token in _tokens(text):
            if token in index:
                out[index[token]] += 1.0
        return out / max(1.0, np.linalg.norm(out))

    chosen = np.array([vec(str(r.get("prompt", "")) + " " + str(r.get("chosen", ""))) for r in data])
    rejected = np.array([vec(str(r.get("prompt", "")) + " " + str(r.get("rejected", ""))) for r in data])
    return chosen, rejected, vocab


def fit_bradley_terry(
    data: list[dict[str, Any]], steps: int = 300, learning_rate: float = 0.05, seed: int = 0
) -> dict[str, Any]:
    """Fit P(chosen > rejected) = sigmoid(w . (x_chosen - x_rejected)) by GD."""
    chosen, rejected, vocab = preference_features(data)
    diff = chosen - rejected
    rng = np.random.default_rng(seed)
    w = rng.normal(0, 0.01, diff.shape[1])
    losses: list[float] = []
    accuracies: list[float] = []
    for step in range(steps):
        logits = diff @ w
        probs = 1.0 / (1.0 + np.exp(-np.clip(logits, -20, 20)))
        loss = float(np.mean(np.logaddexp(0, -np.clip(logits, -20, 20))))
        grad = diff.T @ (probs - 1.0) / len(diff)
        w -= learning_rate * grad
        if step % max(1, steps // 100) == 0:
            losses.append(loss)
            accuracies.append(float(np.mean(probs >= 0.5)))
    logits = diff @ w
    probs = 1.0 / (1.0 + np.exp(-np.clip(logits, -20, 20)))
    top = np.argsort(np.abs(w))[::-1][:10]
    return {
        "metrics": {
            "final_loss": float(np.mean(np.logaddexp(0, -np.clip(logits, -20, 20)))),
            "pairwise_accuracy": float(np.mean(probs >= 0.5)),
            "n_pairs": len(data),
            "n_features": len(vocab),
        },
        "series": {"step": list(range(0, steps, max(1, steps // 100)))[: len(losses)], "loss": losses, "accuracy": accuracies},
        "artifacts": {"weights": {vocab[i]: float(w[i]) for i in top}},
    }


def reward_hacking_simulation(gap: float = 0.6, n_points: int = 30, seed: int = 0) -> dict[str, Any]:
    """Proxy reward = true reward + gap * exploitable feature. As optimisation
    pressure grows the policy drifts toward the exploitable feature and true
    reward falls — a stylised but faithful Goodhart/Laffer curve."""
    rng = np.random.default_rng(seed)
    pressure = np.linspace(0, 3, n_points)
    exploit = np.clip(pressure - 0.9, 0, None)
    true_reward = 1.0 - 0.18 * pressure ** 2 + gap * exploit - gap * exploit ** 1.6
    proxy_reward = true_reward + gap * exploit + rng.normal(0, 0.01, n_points)
    peak = int(np.argmax(true_reward))
    return {
        "series": {
            "pressure": pressure.round(3).tolist(),
            "true_reward": true_reward.round(4).tolist(),
            "proxy_reward": proxy_reward.round(4).tolist(),
        },
        "metrics": {
            "peak_true_reward": float(true_reward[peak]),
            "pressure_at_peak": float(pressure[peak]),
            "final_true_reward": float(true_reward[-1]),
            "final_proxy_reward": float(proxy_reward[-1]),
            "overoptimisation_drop": float(true_reward[peak] - true_reward[-1]),
        },
        "parameters": {"gap": gap, "seed": seed},
    }


def dpo_toy(
    preferred: list[float], dispreferred: list[float], beta: float = 0.1, steps: int = 200, learning_rate: float = 0.05
) -> dict[str, Any]:
    """DPO on scalar implicit rewards: L = -log sigmoid(beta*(delta_chosen - delta_rejected)).
    `preferred`/`dispreferred` are reference log-probabilities; the trainable
    scalar shifts are what the gradient updates."""
    if len(preferred) != len(dispreferred) or not preferred:
        raise ValueError("preferred and dispreferred must have equal non-zero length")
    chosen_ref = np.asarray(preferred, dtype=float)
    rejected_ref = np.asarray(dispreferred, dtype=float)
    delta_chosen = np.zeros_like(chosen_ref)
    delta_rejected = np.zeros_like(rejected_ref)
    losses: list[float] = []
    margins: list[float] = []
    for step in range(steps):
        margin = beta * ((chosen_ref + delta_chosen) - (rejected_ref + delta_rejected))
        sigmoid = 1.0 / (1.0 + np.exp(-np.clip(margin, -20, 20)))
        loss = float(np.mean(np.logaddexp(0, -np.clip(margin, -20, 20))))
        # dL/dmargin = sigmoid(-margin); chain through beta * delta terms.
        grad = -(1.0 - sigmoid) * beta / len(margin)
        delta_chosen -= learning_rate * grad
        delta_rejected += learning_rate * grad  # push rejected down
        if step % max(1, steps // 100) == 0:
            losses.append(loss)
            margins.append(float(np.mean(margin)))
    final_margin = beta * ((chosen_ref + delta_chosen) - (rejected_ref + delta_rejected))
    return {
        "metrics": {
            "final_loss": float(np.mean(np.logaddexp(0, -np.clip(final_margin, -20, 20)))),
            "final_margin": float(np.mean(final_margin)),
            "pairwise_accuracy": float(np.mean(final_margin > 0)),
            "beta": beta,
        },
        "series": {
            "step": list(range(0, steps, max(1, steps // 100)))[: len(losses)],
            "loss": losses,
            "margin": margins,
        },
        "artifacts": {
            "delta_chosen": delta_chosen.round(4).tolist(),
            "delta_rejected": delta_rejected.round(4).tolist(),
        },
    }


def pref8_example() -> dict[str, Any]:
    ds = get_dataset("pref8")
    return fit_bradley_terry(ds["items"], steps=300, learning_rate=0.05)
