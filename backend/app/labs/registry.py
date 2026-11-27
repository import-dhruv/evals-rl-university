"""Algorithm catalogue: the single source of truth for runnable labs."""
from __future__ import annotations

from typing import Any, Callable

from . import bandits, foundations, preferences, tabular_rl
from .datasets import get_dataset
from .gridworld import Gridworld


def _value_iteration(size: int = 4, gamma: float = 0.9, theta: float = 1e-6, max_iterations: int = 500, **_: Any) -> dict:
    out = tabular_rl.value_iteration(Gridworld(size=size), gamma=gamma, theta=theta, max_iterations=max_iterations)
    return {
        "metrics": {"iterations": out["iterations"], "final_delta": out["deltas"][-1]},
        "series": {"iteration": list(range(len(out["deltas"]))), "max_delta": out["deltas"]},
        "artifacts": {"values": out["values"], "policy": out["policy"], "grid_size": size},
    }


def _policy_iteration(size: int = 4, gamma: float = 0.9, max_iterations: int = 100, **_: Any) -> dict:
    out = tabular_rl.policy_iteration(Gridworld(size=size), gamma=gamma, max_iterations=max_iterations)
    return {
        "metrics": {"iterations": out["iterations"]},
        "series": {"iteration": out["sweeps"], "value_at_start": [0] * len(out["sweeps"])},
        "artifacts": {"values": out["values"], "policy": out["policy"], "grid_size": size},
    }


def _bradley_terry(steps: int = 300, learning_rate: float = 0.05, **_: Any) -> dict:
    return preferences.fit_bradley_terry(get_dataset("pref8")["items"], steps=steps, learning_rate=learning_rate)


def _dpo_toy(**config: Any) -> dict:
    config.pop("seed", None)
    return preferences.dpo_toy(**config)


def _gd(**config: Any) -> dict:
    out = foundations.gradient_descent(**config)
    return {
        "metrics": {"final_x": out["final_x"], "final_value": out["final_value"]},
        "series": {"path": out["path"]},
    }


def _mc(**config: Any) -> dict:
    out = foundations.monte_carlo_expectation(**config)
    return {
        "metrics": {k: v for k, v in out.items() if k != "running_mean"},
        "series": {"running_mean": out["running_mean"]},
    }


def _markov(**config: Any) -> dict:
    out = foundations.markov_chain(**config)
    return {
        "metrics": {"stationary": out["stationary"], "empirical": out["empirical"]},
        "series": {"trajectory": out["trajectory"]},
    }


ALGORITHMS: dict[str, dict[str, Any]] = {
    "epsilon_greedy": {
        "title": "Epsilon-greedy bandit", "track": "RL", "level": "foundational",
        "description": "Explore uniformly with probability epsilon, exploit the best empirical arm otherwise.",
        "defaults": {"n_steps": 500, "n_seeds": 5, "epsilon": 0.1, "means": [0.1, 0.4, 1.5, 0.2]},
        "run": lambda **c: bandits.run_bandit("epsilon_greedy", **c),
    },
    "ucb": {
        "title": "Upper Confidence Bound bandit", "track": "RL", "level": "foundational",
        "description": "Select the arm maximising estimate plus a confidence bonus c*sqrt(log t / n).",
        "defaults": {"n_steps": 500, "n_seeds": 5, "c": 2.0, "means": [0.1, 0.4, 1.5, 0.2]},
        "run": lambda **c: bandits.run_bandit("ucb", **c),
    },
    "thompson": {
        "title": "Thompson sampling bandit", "track": "RL", "level": "foundational",
        "description": "Sample from the posterior belief over arm means and act on the draw.",
        "defaults": {"n_steps": 500, "n_seeds": 5, "means": [0.1, 0.4, 1.5, 0.2]},
        "run": lambda **c: bandits.run_bandit("thompson", **c),
    },
    "q_learning": {
        "title": "Q-learning (Gridworld)", "track": "RL", "level": "foundational",
        "description": "Off-policy temporal-difference control with a max operator over next actions.",
        "defaults": {"size": 4, "n_episodes": 300, "alpha": 0.1, "gamma": 0.9, "epsilon": 0.1, "slip": 0.1},
        "run": lambda **c: tabular_rl.run_tabular("q_learning", **c),
    },
    "sarsa": {
        "title": "SARSA (Gridworld)", "track": "RL", "level": "foundational",
        "description": "On-policy temporal-difference control using the actually chosen next action.",
        "defaults": {"size": 4, "n_episodes": 300, "alpha": 0.1, "gamma": 0.9, "epsilon": 0.1, "slip": 0.1},
        "run": lambda **c: tabular_rl.run_tabular("sarsa", **c),
    },
    "expected_sarsa": {
        "title": "Expected SARSA (Gridworld)", "track": "RL", "level": "intermediate",
        "description": "TD control using the expectation over the epsilon-greedy policy instead of a sample.",
        "defaults": {"size": 4, "n_episodes": 300, "alpha": 0.1, "gamma": 0.9, "epsilon": 0.1, "slip": 0.1},
        "run": lambda **c: tabular_rl.run_tabular("expected_sarsa", **c),
    },
    "value_iteration": {
        "title": "Value iteration (Gridworld)", "track": "RL", "level": "foundational",
        "description": "Dynamic programming: repeatedly apply the Bellman optimality operator.",
        "defaults": {"size": 4, "gamma": 0.9, "theta": 0.000001, "max_iterations": 500},
        "run": _value_iteration,
    },
    "policy_iteration": {
        "title": "Policy iteration (Gridworld)", "track": "RL", "level": "foundational",
        "description": "Alternate full policy evaluation with greedy policy improvement.",
        "defaults": {"size": 4, "gamma": 0.9, "max_iterations": 100},
        "run": _policy_iteration,
    },
    "gradient_descent": {
        "title": "Gradient descent", "track": "Math", "level": "foundational",
        "description": "Follow the negative gradient of a scalar objective; inspect the optimisation path.",
        "defaults": {"func": "quadratic", "lr": 0.1, "steps": 60, "start": 4.0},
        "run": _gd,
    },
    "monte_carlo": {
        "title": "Monte Carlo expectation", "track": "Math", "level": "foundational",
        "description": "Estimate expectation and variance by sampling; compare with the analytic value.",
        "defaults": {"n": 10000, "distribution": "uniform"},
        "run": _mc,
    },
    "markov_chain": {
        "title": "Markov chain simulation", "track": "Math", "level": "foundational",
        "description": "Simulate a finite chain and compare the empirical distribution to the stationary one.",
        "defaults": {"n_steps": 500},
        "run": _markov,
    },
    "bradley_terry": {
        "title": "Bradley-Terry reward model", "track": "RLHF", "level": "intermediate",
        "description": "Fit P(chosen > rejected) = sigmoid(w·(x_c - x_r)) on preference pairs.",
        "defaults": {"steps": 300, "learning_rate": 0.05},
        "run": _bradley_terry,
    },
    "reward_hacking": {
        "title": "Reward hacking simulator", "track": "RLHF", "level": "intermediate",
        "description": "Show how optimisation pressure diverges proxy and true reward (Goodhart's law).",
        "defaults": {"gap": 0.6, "n_points": 30},
        "run": preferences.reward_hacking_simulation,
    },
    "dpo_toy": {
        "title": "DPO toy lab", "track": "RLHF", "level": "intermediate",
        "description": "Minimise the DPO logistic loss on scalar preference margins from scratch.",
        "defaults": {"preferred": [-1.0, -0.8, -1.2, -0.5, -0.9, -0.7, -1.1, -0.6], "dispreferred": [-2.0, -2.4, -1.8, -2.2, -2.6, -1.9, -2.1, -2.3], "beta": 0.1, "steps": 200, "learning_rate": 0.05},
        "run": _dpo_toy,
    },
}


def catalogue() -> list[dict[str, Any]]:
    return [
        {
            "name": name,
            "title": spec["title"],
            "track": spec["track"],
            "level": spec["level"],
            "description": spec["description"],
            "defaults": spec["defaults"],
        }
        for name, spec in ALGORITHMS.items()
    ]


DEFAULT_LIMITS = {"n_steps": 2000, "n_episodes": 1000, "steps": 1000, "n_seeds": 30, "size": 10, "n": 200000, "n_points": 200}


def run_algorithm(name: str, config: dict[str, Any], seed: int) -> dict[str, Any]:
    if name not in ALGORITHMS:
        raise ValueError(f"unknown algorithm: {name}")
    spec = ALGORITHMS[name]
    merged = dict(spec["defaults"])
    for key, value in config.items():
        if key in merged:
            if key in DEFAULT_LIMITS and isinstance(value, (int, float)):
                value = min(max(value, 1), DEFAULT_LIMITS[key])
            merged[key] = value
    merged["seed"] = seed
    result = spec["run"](**merged)
    return {
        "metrics": result.get("metrics", {}),
        "series": result.get("series", {}),
        "artifacts": result.get("artifacts", {}),
    }
