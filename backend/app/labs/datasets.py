"""Small deterministic inline datasets and a validation pipeline."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from typing import Any


def _build_sentiment() -> list[dict[str, str]]:
    positives = [
        "The results exceeded our expectations and the team celebrated.",
        "This evaluation harness is reliable and easy to maintain.",
        "Training converged quickly and the model improved steadily.",
        "The documentation was clear and the onboarding felt effortless.",
        "Our agent recovered from the error and completed the task.",
        "The new benchmark is diverse and well documented.",
        "Preference annotations were consistent across reviewers.",
        "The reward model generalised to unseen prompts.",
        "Inference latency dropped after the caching change.",
        "The ablation confirmed the value of the KL penalty.",
    ]
    negatives = [
        "The model failed on almost every adversarial example.",
        "Training diverged and the loss grew without bound.",
        "The benchmark was contaminated and results were meaningless.",
        "The agent looped forever and never recovered from the error.",
        "Annotations were inconsistent and agreement was very low.",
        "The reward model exploited a shortcut in the proxy metric.",
        "Latency spiked and the service timed out repeatedly.",
        "The judge showed a strong position bias in pairwise comparisons.",
        "The checkpoint was corrupted and could not be loaded.",
        "The reported gain vanished under a different random seed.",
    ]
    items = [{"text": t, "label": "positive"} for t in positives]
    items += [{"text": t, "label": "negative"} for t in negatives]
    return items


def _build_qa() -> list[dict[str, str]]:
    pairs = [
        ("What is 7 times 8?", "56"),
        ("Capital of France?", "Paris"),
        ("What is the derivative of x^2?", "2x"),
        ("How many planets are in our solar system?", "8"),
        ("What does RLHF stand for?", "reinforcement learning from human feedback"),
        ("Which algorithm uses a clipped surrogate objective?", "PPO"),
        ("What is the discount factor symbol in an MDP?", "gamma"),
        ("Name the author of the DPO paper's first author surname", "rafailov"),
        ("What metric balances precision and recall?", "F1"),
        ("What is the Bellman equation for state value called?", "bellman expectation"),
    ]
    return [{"question": q, "answer": a} for q, a in pairs]


def _build_preferences() -> list[dict[str, Any]]:
    pairs = [
        {"prompt": "Explain overfitting", "chosen": "clear explanation", "rejected": "one word answer"},
        {"prompt": "Write a test", "chosen": "test with edge cases", "rejected": "no test"},
        {"prompt": "Summarise RL", "chosen": "concise and accurate", "rejected": "verbose and wrong"},
        {"prompt": "Debug a crash", "chosen": "identifies root cause", "rejected": "guesses randomly"},
        {"prompt": "Design a benchmark", "chosen": "controls contamination", "rejected": "uses training data"},
        {"prompt": "Compare models", "chosen": "reports uncertainty", "rejected": "reports single number"},
        {"prompt": "Design reward", "chosen": "mentions hacking risk", "rejected": "ignores hacking"},
        {"prompt": "Plan an agent", "chosen": "tracks tool failures", "rejected": "assumes success"},
    ]
    return pairs


DATASETS: dict[str, dict[str, Any]] = {
    "sentiment20": {
        "kind": "text_classification",
        "description": "20 balanced sentiment examples for metric and significance labs.",
        "items": _build_sentiment(),
        "labels": ["negative", "positive"],
    },
    "qa10": {
        "kind": "exact_match",
        "description": "10 short factual/math questions for exact-match evaluation labs.",
        "items": _build_qa(),
        "labels": [],
    },
    "pref8": {
        "kind": "pairwise_preference",
        "description": "8 synthetic chosen/rejected preference pairs for reward-model labs.",
        "items": _build_preferences(),
        "labels": [],
    },
}


def checksum(items: Any) -> str:
    return hashlib.sha256(json.dumps(items, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def list_datasets() -> list[dict[str, Any]]:
    return [
        {
            "slug": slug,
            "kind": spec["kind"],
            "description": spec["description"],
            "size": len(spec["items"]),
            "checksum": checksum(spec["items"]),
        }
        for slug, spec in DATASETS.items()
    ]


def get_dataset(slug: str) -> dict[str, Any]:
    if slug not in DATASETS:
        raise ValueError(f"unknown dataset: {slug}. Available: {', '.join(DATASETS)}")
    spec = DATASETS[slug]
    return {"slug": slug, **spec, "checksum": checksum(spec["items"])}


def validate_dataset(slug: str) -> dict[str, Any]:
    """Pipeline: schema, type, duplicate, label-balance and checksum checks."""
    ds = get_dataset(slug)
    items = ds["items"]
    issues: list[str] = []
    if not items:
        issues.append("dataset is empty")
    keys = set().union(*(set(i.keys()) for i in items)) if items else set()
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            issues.append(f"item {i} is not an object")
            continue
        for key in ("text", "answer", "chosen", "rejected"):
            if key in item and (not isinstance(item[key], str) or not item[key].strip()):
                issues.append(f"item {i} has empty or non-string {key}")
    serialised = [json.dumps(i, sort_keys=True) for i in items]
    duplicates = len(serialised) - len(set(serialised))
    if duplicates:
        issues.append(f"{duplicates} duplicate items")
    label_balance = None
    if ds["labels"]:
        counts = Counter(i.get("label") for i in items)
        label_balance = {label: counts.get(label, 0) for label in ds["labels"]}
        if label_balance and max(label_balance.values()) > 2 * max(1, min(label_balance.values())):
            issues.append("label balance ratio exceeds 2x")
    return {
        "slug": slug,
        "n": len(items),
        "schema_keys": sorted(keys),
        "duplicates": duplicates,
        "label_balance": label_balance,
        "checksum": ds["checksum"],
        "issues": issues,
        "valid": not issues,
    }
