"""Small stochastic Gridworld environment (Sutton & Barto style)."""
from __future__ import annotations

import random
from typing import Any

# actions: 0=up, 1=right, 2=down, 3=left
ACTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


class Gridworld:
    def __init__(
        self,
        size: int = 4,
        goal: tuple[int, int] | None = None,
        pits: list[tuple[int, int]] | None = None,
        slip: float = 0.1,
        step_reward: float = -0.04,
    ):
        self.size = int(min(max(size, 3), 10))
        self.goal = goal or (self.size - 1, self.size - 1)
        self.pits = set(pits or [(self.size - 2, self.size - 1)])
        self.slip = float(slip)
        self.step_reward = float(step_reward)
        self.start = (0, 0)
        self.state = self.start

    @property
    def n_states(self) -> int:
        return self.size * self.size

    @property
    def n_actions(self) -> int:
        return 4

    def idx(self, state: tuple[int, int]) -> int:
        return state[0] * self.size + state[1]

    def state_from_idx(self, idx: int) -> tuple[int, int]:
        return divmod(idx, self.size)

    def reset(self, rng: random.Random | None = None) -> int:
        self.state = self.start
        return self.idx(self.state)

    def step(self, action: int, rng: random.Random) -> tuple[int, float, bool, dict[str, Any]]:
        # Terminal states are absorbing and yield no further reward. Without
        # this, an agent can repeatedly step into a wall while "on" the goal
        # and collect unbounded reward.
        if self.state == self.goal or self.state in self.pits:
            return self.idx(self.state), 0.0, True, {"event": "terminal"}
        r = rng.random()
        if r < self.slip / 2:
            action = (action - 1) % 4
        elif r < self.slip:
            action = (action + 1) % 4
        dr, dc = ACTIONS[action]
        row, col = self.state
        nr, nc = row + dr, col + dc
        if not (0 <= nr < self.size and 0 <= nc < self.size):
            nr, nc = row, col
        self.state = (nr, nc)
        if (nr, nc) == self.goal:
            return self.idx(self.state), 1.0, True, {"event": "goal"}
        if (nr, nc) in self.pits:
            return self.idx(self.state), -1.0, True, {"event": "pit"}
        return self.idx(self.state), self.step_reward, False, {"event": "step"}

    def model(self) -> tuple[np.ndarray, np.ndarray]:
        """Exact transition probabilities P[s,a,s'] and rewards R[s,a,s']."""
        import numpy as np

        P = np.zeros((self.n_states, self.n_actions, self.n_states))
        R = np.zeros((self.n_states, self.n_actions, self.n_states))
        probs = [(1 - self.slip), self.slip / 2, self.slip / 2]
        for s in range(self.n_states):
            row, col = self.state_from_idx(s)
            if (row, col) == self.goal or (row, col) in self.pits:
                P[s, :, s] = 1.0
                continue  # absorbing: zero reward, self-loop
            for a in range(4):
                for p, delta in zip(probs, [0, -1, 1]):
                    aa = (a + delta) % 4
                    dr, dc = ACTIONS[aa]
                    nr, nc = row + dr, col + dc
                    if not (0 <= nr < self.size and 0 <= nc < self.size):
                        nr, nc = row, col
                    s2 = self.idx((nr, nc))
                    reward = (
                        1.0 if (nr, nc) == self.goal else -1.0 if (nr, nc) in self.pits else self.step_reward
                    )
                    P[s, a, s2] += p
                    R[s, a, s2] = reward
        return P, R
