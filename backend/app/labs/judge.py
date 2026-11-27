"""Deterministic simulator for LLM-as-a-Judge biases and calibration."""
from __future__ import annotations

from typing import Any

import numpy as np


def simulate_judge_bias(
    n: int = 200,
    position_bias: float = 0.0,
    verbosity_bias: float = 0.0,
    self_preference: float = 0.0,
    seed: int = 0,
) -> dict[str, Any]:
    """Ground truth is a fair coin; the judge's decision is perturbed by
    position, verbosity and self-preference effects. Agreement with truth is
    the calibration signal we want learners to measure."""
    rng = np.random.default_rng(seed)
    n = int(min(max(n, 10), 5000))
    truth = rng.integers(0, 2, n)  # 0 = A wins, 1 = B wins
    verbosity_diff = rng.normal(0, 1, n)  # positive means B is longer
    self_cue = rng.integers(0, 2, n)  # 1 means B is from the judge's own family

    logits = np.zeros(n)
    logits += position_bias * 2.0  # systematic preference for position A
    logits -= verbosity_bias * verbosity_diff
    logits -= self_preference * self_cue * 1.5
    prob_a = 1.0 / (1.0 + np.exp(-np.clip(logits, -20, 20)))
    judgement = (rng.random(n) > prob_a).astype(int)  # 0 = A wins

    agreement = float(np.mean(judgement == truth))
    a_rate = float(np.mean(judgement == 0))
    verbose_win_rate = float(np.mean(judgement[verbosity_diff > 0.5] == 1))
    self_win_rate = float(np.mean(judgement[self_cue == 1] == 1))

    # Swap A/B and re-judge: position bias should flip decisions.
    swapped_logits = -position_bias * 2.0 - verbosity_bias * (-verbosity_diff) - self_preference * (1 - self_cue) * 1.5
    swapped_prob_a = 1.0 / (1.0 + np.exp(-np.clip(swapped_logits, -20, 20)))
    swapped = (rng.random(n) > swapped_prob_a).astype(int)
    position_consistency = float(np.mean(swapped == (1 - judgement)))

    # Calibration bins based on a proxy confidence (distance of logit from 0).
    confidence = np.clip(np.abs(logits) / 4.0, 0, 1)
    bins = np.linspace(0, 1, 6)
    calibration = []
    for i in range(5):
        mask = (confidence >= bins[i]) & (confidence < bins[i + 1])
        if mask.any():
            calibration.append(
                {
                    "bin": f"{bins[i]:.1f}-{bins[i + 1]:.1f}",
                    "n": int(mask.sum()),
                    "predicted_confidence": float(np.mean(0.5 + 0.5 * confidence[mask])),
                    "empirical_agreement": float(np.mean(judgement[mask] == truth[mask])),
                }
            )

    return {
        "n": n,
        "metrics": {
            "agreement_with_ground_truth": agreement,
            "a_win_rate": a_rate,
            "verbose_option_win_rate": verbose_win_rate,
            "own_family_win_rate": self_win_rate,
            "position_swap_consistency": position_consistency,
        },
        "series": {
            "truth_a": truth[:200].tolist(),
            "judge_a": judgement[:200].tolist(),
            "verbosity_diff": verbosity_diff[:200].round(3).tolist(),
        },
        "calibration": calibration,
        "parameters": {
            "position_bias": position_bias,
            "verbosity_bias": verbosity_bias,
            "self_preference": self_preference,
            "seed": seed,
        },
    }
