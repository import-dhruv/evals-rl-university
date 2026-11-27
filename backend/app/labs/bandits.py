"""Multi-armed bandit environment and three real learning algorithms."""
from __future__ import annotations

import math
from typing import Any

import numpy as np


class GaussianBandit:
    def __init__(self, means: list[float], noise: float = 1.0, seed: int = 0):
        self.means = np.asarray(means, dtype=float)
        self.noise = float(noise)
        self.rng = np.random.default_rng(seed)
        self.best = int(np.argmax(self.means))

    def step(self, action: int) -> float:
        return float(self.rng.normal(self.means[action], self.noise))


def run_bandit(
    algorithm: str = "epsilon_greedy",
    means: list[float] | None = None,
    n_steps: int = 500,
    n_seeds: int = 5,
    epsilon: float = 0.1,
    c: float = 2.0,
    horizon: int | None = None,
    seed: int = 0,
) -> dict[str, Any]:
    means = means or [0.1, 0.4, 1.5, 0.2]
    n_steps = int(min(max(n_steps, 10), 2000))
    n_seeds = int(min(max(n_seeds, 1), 30))
    all_rewards = np.zeros((n_seeds, n_steps))
    all_optimal = np.zeros((n_seeds, n_steps))

    for s in range(n_seeds):
        env = GaussianBandit(means, seed=seed + s)
        k = len(means)
        counts = np.zeros(k)
        estimates = np.zeros(k)
        for t in range(n_steps):
            if algorithm == "ucb":
                uncapped = counts == 0
                bonus = np.where(uncapped, np.inf, c * np.sqrt(math.log(t + 1) / np.maximum(counts, 1)))
                action = int(np.argmax(estimates + bonus))
            elif algorithm == "thompson":
                # Gaussian posterior with known prior variance 1 and likelihood variance 1.
                precision = 1.0 + counts
                posterior_mean = estimates * counts / precision
                posterior_sd = 1.0 / np.sqrt(precision)
                action = int(np.argmax(np.random.default_rng(seed + s * 1_000_003 + t).normal(posterior_mean, posterior_sd)))
            else:
                eps = epsilon / (1 + t / max(horizon or n_steps, 1)) if horizon else epsilon
                action = int(np.argmax(estimates)) if np.random.default_rng(seed + s * 7 + t).random() > eps else int(
                    np.random.default_rng(seed + s * 13 + t).integers(k)
                )
            reward = env.step(action)
            counts[action] += 1
            estimates[action] += (reward - estimates[action]) / counts[action]
            all_rewards[s, t] = reward
            all_optimal[s, t] = int(action == env.best)

    mean_reward = all_rewards.mean(axis=0)
    stride = max(1, n_steps // 200)
    return {
        "algorithm": algorithm,
        "means": means,
        "n_steps": n_steps,
        "n_seeds": n_seeds,
        "series": {
            "steps": list(range(0, n_steps, stride)),
            "average_reward": mean_reward[::stride].tolist(),
            "optimal_action_rate": all_optimal.mean(axis=0)[::stride].tolist(),
        },
        "metrics": {
            "final_average_reward": float(mean_reward[-n_steps // 10 :].mean()),
            "final_optimal_action_rate": float(all_optimal[:, -n_steps // 10 :].mean()),
            "cumulative_regret": float((np.array(means).max() - mean_reward).sum()),
        },
    }
