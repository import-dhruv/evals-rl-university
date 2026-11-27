"""Dynamic programming and tabular RL algorithms for the Gridworld."""
from __future__ import annotations

import random
from typing import Any

import numpy as np

from .gridworld import Gridworld


def value_iteration(env: Gridworld, gamma: float = 0.9, theta: float = 1e-6, max_iterations: int = 500) -> dict[str, Any]:
    P, R = env.model()
    V = np.zeros(env.n_states)
    deltas: list[float] = []
    for it in range(max_iterations):
        delta = 0.0
        for s in range(env.n_states):
            q_s = (P[s] * R[s]).sum(axis=1) + gamma * P[s] @ V
            best = float(q_s.max())
            delta = max(delta, abs(best - V[s]))
            V[s] = best
        deltas.append(delta)
        if delta < theta:
            break
    policy = greedy_policy(env, V, gamma)
    return {"values": V.tolist(), "policy": policy, "iterations": it + 1, "deltas": deltas}


def greedy_policy(env: Gridworld, V: np.ndarray, gamma: float) -> list[int]:
    P, R = env.model()
    return [
        int(np.argmax((P[s] * R[s]).sum(axis=1) + gamma * P[s] @ V))
        for s in range(env.n_states)
    ]


def policy_evaluation(env: Gridworld, policy: list[int], gamma: float = 0.9, theta: float = 1e-6) -> np.ndarray:
    P, R = env.model()
    V = np.zeros(env.n_states)
    while True:
        delta = 0.0
        for s in range(env.n_states):
            a = policy[s]
            v = float(np.sum(P[s, a] * (R[s, a] + gamma * V)))
            delta = max(delta, abs(v - V[s]))
            V[s] = v
        if delta < theta:
            return V


def policy_iteration(env: Gridworld, gamma: float = 0.9, max_iterations: int = 100) -> dict[str, Any]:
    policy = [0] * env.n_states
    sweeps: list[int] = []
    for it in range(max_iterations):
        V = policy_evaluation(env, policy, gamma)
        new_policy = greedy_policy(env, V, gamma)
        sweeps.append(it + 1)
        if new_policy == policy:
            break
        policy = new_policy
    return {"values": V.tolist(), "policy": policy, "iterations": it + 1, "sweeps": sweeps}


def _epsilon_greedy(q: np.ndarray, state: int, epsilon: float, rng: random.Random) -> int:
    if rng.random() < epsilon:
        return rng.randrange(q.shape[1])
    return int(np.argmax(q[state]))


def _expected_q(q: np.ndarray, state: int, epsilon: float) -> float:
    best = int(np.argmax(q[state]))
    n = q.shape[1]
    return sum(
        ((1 - epsilon) + epsilon / n if a == best else epsilon / n) * q[state, a] for a in range(n)
    )


def run_tabular(
    algorithm: str = "q_learning",
    size: int = 4,
    n_episodes: int = 300,
    alpha: float = 0.1,
    gamma: float = 0.9,
    epsilon: float = 0.1,
    seed: int = 0,
    slip: float = 0.1,
) -> dict[str, Any]:
    env = Gridworld(size=size, slip=slip)
    rng = random.Random(seed)
    Q = np.zeros((env.n_states, env.n_actions))
    episode_rewards: list[float] = []
    episode_lengths: list[int] = []
    policy_snapshots: list[list[int]] = []
    last_trajectory: list[int] = []
    snapshot_every = max(1, n_episodes // 6)

    for ep in range(n_episodes):
        state = env.reset(rng)
        total = 0.0
        length = 0
        trajectory = [state]
        for _ in range(env.n_states * 6):
            action = _epsilon_greedy(Q, state, epsilon, rng)
            next_state, reward, done, _ = env.step(action, rng)
            target = reward + gamma * (
                float(np.max(Q[next_state])) if algorithm == "q_learning" else _expected_q(Q, next_state, epsilon)
            )
            if algorithm == "expected_sarsa":
                Q[state, action] += alpha * (target - Q[state, action])
            elif algorithm == "sarsa":
                next_action = _epsilon_greedy(Q, next_state, epsilon, rng)
                target = reward + gamma * Q[next_state, next_action]
                Q[state, action] += alpha * (target - Q[state, action])
            else:  # q_learning
                Q[state, action] += alpha * (target - Q[state, action])
            state = next_state
            trajectory.append(state)
            total += reward
            length += 1
            if done:
                break
        episode_rewards.append(total)
        episode_lengths.append(length)
        if ep % snapshot_every == 0:
            policy_snapshots.append([int(np.argmax(row)) for row in Q])
        if ep == n_episodes - 1:
            last_trajectory = trajectory

    stride = max(1, n_episodes // 200)
    window = max(1, n_episodes // 20)
    smoothed = [
        float(np.mean(episode_rewards[i : i + window])) for i in range(0, n_episodes, window)
    ]
    return {
        "algorithm": algorithm,
        "n_episodes": n_episodes,
        "series": {
            "episodes": list(range(0, n_episodes, stride)),
            "reward": episode_rewards[::stride],
            "smoothed_reward": smoothed,
            "length": episode_lengths[::stride],
        },
        "metrics": {
            "final_window_reward": float(np.mean(episode_rewards[-window:])),
            "success_rate": float(np.mean([r > 0 for r in episode_rewards[-window:]])),
            "mean_steps": float(np.mean(episode_lengths[-window:])),
        },
        "artifacts": {
            "q_table": Q.tolist(),
            "q_heatmap_max": Q.max(axis=1).reshape(size, size).tolist(),
            "policy": [int(np.argmax(row)) for row in Q],
            "policy_snapshots": policy_snapshots,
            "last_trajectory": last_trajectory,
            "grid_size": size,
        },
    }
