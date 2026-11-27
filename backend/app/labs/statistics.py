"""Statistical comparison helpers for evaluation results."""
from __future__ import annotations

import math
import random
from typing import Sequence

from .metrics import accuracy


def bootstrap_ci(values: Sequence[float], confidence: float = 0.95, n_resamples: int = 2000, seed: int = 0) -> dict:
    if not values:
        raise ValueError("bootstrap_ci requires non-empty values")
    rng = random.Random(seed)
    n = len(values)
    means = []
    for _ in range(n_resamples):
        means.append(sum(values[rng.randrange(n)] for _ in range(n)) / n)
    means.sort()
    alpha = (1 - confidence) / 2
    lo = means[max(0, int(alpha * n_resamples))]
    hi = means[min(n_resamples - 1, int((1 - alpha) * n_resamples))]
    return {"mean": sum(values) / n, "low": lo, "high": hi, "confidence": confidence, "n": n}


def paired_t_test(diffs: Sequence[float]) -> dict:
    """Two-sided paired t-test against zero mean difference. Uses a normal approximation
    for the tail probability (good for n >= ~30); the t statistic itself is exact."""
    n = len(diffs)
    if n < 2:
        raise ValueError("paired_t_test needs at least two paired differences")
    mean = sum(diffs) / n
    var = sum((d - mean) ** 2 for d in diffs) / (n - 1)
    se = math.sqrt(var / n) if var > 0 else 0.0
    t = mean / se if se else (math.inf if mean else 0.0)
    # Normal approximation to the two-sided p-value via erf.
    p = math.erfc(abs(t) / math.sqrt(2)) if math.isfinite(t) else 0.0
    return {"t": t, "df": n - 1, "mean_difference": mean, "p_value_normal_approx": p, "n": n}


def mcnemar_test(correct_a: Sequence[int], correct_b: Sequence[int]) -> dict:
    """Exact binomial McNemar test on discordant pairs."""
    if len(correct_a) != len(correct_b):
        raise ValueError("mcnemar_test length mismatch")
    b = sum(int(x == 1 and y == 0) for x, y in zip(correct_a, correct_b))
    c = sum(int(x == 0 and y == 1) for x, y in zip(correct_a, correct_b))
    n = b + c
    if n == 0:
        return {"b": b, "c": c, "p_value": 1.0, "note": "no discordant pairs"}
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n) * 2
    return {"b": b, "c": c, "p_value": min(1.0, p), "exact_binomial": True}


def compare_models(model_a: Sequence[str], model_b: Sequence[str], reference: Sequence[str], seed: int = 0) -> dict:
    correct_a = [int(p == r) for p, r in zip(model_a, reference)]
    correct_b = [int(p == r) for p, r in zip(model_b, reference)]
    acc_a = accuracy(model_a, reference)
    acc_b = accuracy(model_b, reference)
    diffs = [a - b for a, b in zip(correct_a, correct_b)]
    return {
        "accuracy_a": acc_a,
        "accuracy_b": acc_b,
        "delta": acc_a - acc_b,
        "ci_a": bootstrap_ci(correct_a, seed=seed),
        "ci_b": bootstrap_ci(correct_b, seed=seed),
        "ci_difference": bootstrap_ci(diffs, seed=seed + 1),
        "paired_t": paired_t_test(diffs),
        "mcnemar": mcnemar_test(correct_a, correct_b),
    }
