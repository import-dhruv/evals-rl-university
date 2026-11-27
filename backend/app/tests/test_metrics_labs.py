"""Unit tests for lab algorithms against hand-computed values."""
from __future__ import annotations

import numpy as np
import pytest

from app.labs import bandits, foundations, metrics, preferences, statistics, tabular_rl
from app.labs.gridworld import Gridworld
from app.labs.registry import run_algorithm


def test_metrics_basic():
    p = ["pos", "neg", "pos", "neg"]
    r = ["pos", "pos", "neg", "neg"]
    assert metrics.accuracy(p, r) == 0.5
    assert metrics.precision_recall_f1(p, r, "pos") == {
        "precision": 0.5, "recall": 0.5, "f1": 0.5, "tp": 1, "fp": 1, "fn": 1,
    }
    assert metrics.exact_match(["Paris.", "paris"], ["paris", "PARIS"], normalize=True) == 1.0


def test_confusion_matrix_orientation():
    cm = metrics.confusion_matrix(["a", "b"], ["a", "a"], labels=["a", "b"])
    assert cm["matrix"] == [[1, 1], [0, 0]]  # rows = actual


def test_metrics_length_validation():
    with pytest.raises(ValueError):
        metrics.accuracy(["a"], ["a", "b"])


def test_mcnemar_and_paired_t():
    assert statistics.mcnemar_test([1, 1, 1], [0, 0, 0])["p_value"] == pytest.approx(0.25)
    assert statistics.mcnemar_test([1, 1], [1, 1])["p_value"] == 1.0
    import math

    assert math.isinf(statistics.paired_t_test([1, 1, 1, 1])["t"])  # zero variance
    assert statistics.paired_t_test([1, 2, 3, 4])["mean_difference"] == 2.5


def test_bootstrap_ci_contains_mean():
    out = statistics.bootstrap_ci([0, 1, 0, 1, 1, 0], seed=3)
    assert out["low"] <= out["mean"] <= out["high"]


def test_gridworld_model_is_stochastic():
    env = Gridworld(size=4, slip=0.2)
    P, R = env.model()
    assert P.shape == (16, 4, 16)
    assert np.allclose(P.sum(axis=2), 1.0)


def test_bandit_ucb_beats_random():
    out = bandits.run_bandit("ucb", n_steps=300, n_seeds=3, seed=7)
    assert out["metrics"]["final_optimal_action_rate"] > 0.5
    assert len(out["series"]["average_reward"]) > 10


def test_q_learning_improves_over_time():
    out = tabular_rl.run_tabular("q_learning", n_episodes=200, seed=1)
    assert out["metrics"]["final_window_reward"] > out["series"]["reward"][0]
    assert len(out["artifacts"]["last_trajectory"]) >= 1


def test_value_iteration_matches_known_value():
    env = Gridworld(size=3, slip=0.0, step_reward=0.0)
    out = tabular_rl.value_iteration(env, gamma=0.9)
    adjacent = (env.size - 1, env.size - 2)  # one step left of the goal
    assert out["values"][env.idx(adjacent)] == pytest.approx(1.0, abs=1e-6)


def test_gradient_descent_converges():
    out = foundations.gradient_descent(func="quadratic", lr=0.1, steps=60)
    assert abs(out["final_x"] - 2.0) < 1e-4


def test_bradley_terry_fits_pref8():
    from app.labs.datasets import get_dataset

    out = preferences.fit_bradley_terry(get_dataset("pref8")["items"], steps=200)
    assert out["metrics"]["final_loss"] < 0.7
    assert out["metrics"]["pairwise_accuracy"] >= 0.75


def test_dpo_loss_decreases():
    out = preferences.dpo_toy(preferred=[-1.0] * 8, dispreferred=[-2.0] * 8, steps=100)
    assert out["metrics"]["final_margin"] > 0
    assert out["series"]["loss"][-1] <= out["series"]["loss"][0]


def test_registry_catalogue_runs_every_algorithm():
    for name in ("epsilon_greedy", "ucb", "thompson", "q_learning", "sarsa", "expected_sarsa",
                 "value_iteration", "policy_iteration", "gradient_descent", "monte_carlo",
                 "markov_chain", "bradley_terry", "reward_hacking", "dpo_toy"):
        out = run_algorithm(name, {}, seed=0)
        assert isinstance(out["metrics"], dict), name
        assert isinstance(out["series"], dict), name
