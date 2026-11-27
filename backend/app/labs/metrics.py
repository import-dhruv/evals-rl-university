"""Evaluation metrics implemented from scratch (standard library only)."""
from __future__ import annotations

import re
from typing import Sequence


def _check_lengths(predicted: Sequence, reference: Sequence) -> None:
    if len(predicted) != len(reference):
        raise ValueError(f"length mismatch: predicted={len(predicted)} reference={len(reference)}")


def confusion_matrix(predicted: Sequence[str], reference: Sequence[str], labels: Sequence[str] | None = None) -> dict:
    _check_lengths(predicted, reference)
    labels = list(labels) if labels is not None else sorted(set(predicted) | set(reference))
    index = {label: i for i, label in enumerate(labels)}
    matrix = [[0] * len(labels) for _ in labels]
    for p, r in zip(predicted, reference):
        matrix[index[r]][index[p]] += 1  # rows = actual, cols = predicted
    return {"labels": labels, "matrix": matrix}


def accuracy(predicted: Sequence[str], reference: Sequence[str]) -> float:
    _check_lengths(predicted, reference)
    if not reference:
        raise ValueError("empty reference set")
    return sum(int(p == r) for p, r in zip(predicted, reference)) / len(reference)


def exact_match(predicted: Sequence[str], reference: Sequence[str], normalize: bool = False) -> float:
    def norm(s: str) -> str:
        if not normalize:
            return s
        return re.sub(r"[^\w\s]", "", " ".join(s.lower().split()))

    _check_lengths(predicted, reference)
    if not reference:
        raise ValueError("empty reference set")
    return sum(int(norm(p) == norm(r)) for p, r in zip(predicted, reference)) / len(reference)


def precision_recall_f1(
    predicted: Sequence[str], reference: Sequence[str], positive: str
) -> dict[str, float]:
    _check_lengths(predicted, reference)
    tp = sum(int(p == positive and r == positive) for p, r in zip(predicted, reference))
    fp = sum(int(p == positive and r != positive) for p, r in zip(predicted, reference))
    fn = sum(int(p != positive and r == positive) for p, r in zip(predicted, reference))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn}


def classification_report(predicted: Sequence[str], reference: Sequence[str]) -> dict:
    labels = sorted(set(predicted) | set(reference))
    per_label = {label: precision_recall_f1(predicted, reference, label) for label in labels}
    macro = {
        key: sum(entry[key] for entry in per_label.values()) / len(per_label)
        for key in ("precision", "recall", "f1")
    } if per_label else {"precision": 0.0, "recall": 0.0, "f1": 0.0}
    weighted = {}
    total = len(reference) or 1
    for key in ("precision", "recall", "f1"):
        weighted[key] = sum(per_label[l][key] * sum(r == l for r in reference) for l in labels) / total
    return {
        "per_label": per_label,
        "macro": macro,
        "weighted": weighted,
        "accuracy": accuracy(predicted, reference),
        "confusion_matrix": confusion_matrix(predicted, reference, labels),
    }


def cohort_metrics(predicted: Sequence[str], reference: Sequence[str], cohorts: Sequence[str]) -> dict:
    """Slice metrics by cohort — essential for detecting hidden regression."""
    _check_lengths(predicted, reference)
    if len(cohorts) != len(reference):
        raise ValueError("cohorts length mismatch")
    out: dict[str, dict] = {}
    for cohort in sorted(set(cohorts)):
        idx = [i for i, c in enumerate(cohorts) if c == cohort]
        p = [predicted[i] for i in idx]
        r = [reference[i] for i in idx]
        out[cohort] = {"n": len(idx), "accuracy": accuracy(p, r)}
    return out
