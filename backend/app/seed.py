"""Idempotent seeding of curriculum, exercises, datasets, papers and projects."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from .db import SessionLocal, init_db
from .labs.datasets import checksum, DATASETS
from .models import Dataset, Exercise, Lesson, Module, Paper, Project, Task, Track, UniversityEdge, UniversityUnit

CONTENT = Path(__file__).resolve().parent / "content"
LESSONS = CONTENT / "lessons"


def _test(name: str, code: str) -> dict[str, str]:
    return {"name": name, "code": code.strip()}


EXERCISES: dict[str, dict[str, Any]] = {
    "metrics-from-scratch": {
        "title": "Implement precision, recall and F1",
        "prompt": "Return (precision, recall, f1) for a given positive label. Handle the zero-division case by returning 0.0 for an undefined component.",
        "function_name": "precision_recall_f1",
        "starter_code": """def precision_recall_f1(predicted, reference, positive):
    tp = sum(1 for p, r in zip(predicted, reference) if p == positive and r == positive)
    fp = 0  # TODO
    fn = 0  # TODO
    precision = 0.0
    recall = 0.0
    f1 = 0.0
    # TODO: compute the three metrics
    return precision, recall, f1
""",
        "hidden_tests": [
            _test("basic_imbalance", """
p = precision_recall_f1(["pos","neg","pos","neg"], ["pos","pos","neg","neg"], "pos")
assert all(abs(a-b) < 1e-9 for a,b in zip(p, (0.5, 0.5, 0.5))), p
"""),
            _test("no_positive_predictions", """
p = precision_recall_f1(["neg","neg","neg"], ["pos","neg","pos"], "pos")
assert p == (0.0, 0.0, 0.0), p
"""),
            _test("perfect", """
assert precision_recall_f1(["pos","pos"], ["pos","pos"], "pos") == (1.0,1.0,1.0)
"""),
            _test("multiclass_positive", """
p = precision_recall_f1(["a","b","a"], ["a","b","b"], "a")
assert all(abs(a-b) < 1e-9 for a,b in zip(p, (0.5,1.0,2.0/3.0))), p
"""),
        ],
        "hints": ["fp: predicted positive but reference different.", "fn: reference positive but prediction different."],
        "difficulty": "beginner",
        "reference_solution": """def precision_recall_f1(predicted, reference, positive):
    tp = sum(p == positive and r == positive for p, r in zip(predicted, reference))
    fp = sum(p == positive and r != positive for p, r in zip(predicted, reference))
    fn = sum(p != positive and r == positive for p, r in zip(predicted, reference))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1
""",
    },
    "statistical-significance": {
        "title": "Implement McNemar's exact test",
        "prompt": "Given two lists of binary correctness indicators (1=correct), return the exact two-sided McNemar p-value. Return 1.0 when there are no discordant pairs.",
        "function_name": "mcnemar_p",
        "starter_code": """import math

def mcnemar_p(correct_a, correct_b):
    b = 0  # TODO: A correct, B wrong
    c = 0  # TODO: A wrong, B correct
    n = b + c
    if n == 0:
        return 1.0
    # TODO: exact binomial tail
    return 1.0
""",
        "hidden_tests": [
            _test("identical", "assert mcnemar_p([1,1,0],[1,1,0]) == 1.0"),
            _test("three_to_zero", "assert abs(mcnemar_p([1,1,1],[0,0,0]) - 0.25) < 1e-9"),
            _test("one_to_one", "assert abs(mcnemar_p([1,0],[0,1]) - 1.0) < 1e-9"),
        ],
        "hints": ["Use math.comb.", "The exact two-sided p is 2*sum(comb(n,i) for i in range(min(b,c)+1))/2**n."],
        "difficulty": "intermediate",
        "reference_solution": """import math
def mcnemar_p(correct_a, correct_b):
    b = sum(x == 1 and y == 0 for x, y in zip(correct_a, correct_b))
    c = sum(x == 0 and y == 1 for x, y in zip(correct_a, correct_b))
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2**n)
""",
    },
    "llm-as-a-judge": {
        "title": "Implement Cohen's kappa",
        "prompt": "Compute Cohen's kappa for two lists of binary labels (0/1). Return 1.0 for perfect agreement and 0.0 when agreement equals chance.",
        "function_name": "cohens_kappa",
        "starter_code": """def cohens_kappa(a, b):
    po = sum(x == y for x, y in zip(a, b)) / len(a)  # observed agreement
    pe = 0.0  # TODO: chance agreement from marginal frequencies
    return (po - pe) / (1 - pe)
""",
        "hidden_tests": [
            _test("perfect", "assert abs(cohens_kappa([0,1,0,1],[0,1,0,1]) - 1.0) < 1e-9"),
            _test("chance", "assert abs(cohens_kappa([0,1],[0,0])) < 1e-9"),
            _test("partial", "assert abs(cohens_kappa([0,0,1,1],[0,1,1,1]) - 0.5) < 1e-9"),
        ],
        "hints": ["pe = p_a0*p_b0 + p_a1*p_b1.", "Compute marginal proportions with sum(x==1 for x in a)/len(a)."],
        "difficulty": "intermediate",
        "reference_solution": """def cohens_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa = sum(x == 1 for x in a) / n
    pb = sum(x == 1 for x in b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe != 1 else 1.0
""",
    },
    "benchmark-engineering": {
        "title": "Implement n-gram contamination overlap",
        "prompt": "Return the fraction of the query's k-grams that appear in the corpus token list. Tokens are strings; build k-grams as tuples of consecutive tokens.",
        "function_name": "ngram_overlap",
        "starter_code": """def ngram_overlap(query, corpus, k):
    # TODO: build sets of k-grams
    return 0.0
""",
        "hidden_tests": [
            _test("identical", "assert ngram_overlap(['a','b','c'], ['a','b','c'], 2) == 1.0"),
            _test("none", "assert ngram_overlap(['a','b','c'], ['x','y','z'], 2) == 0.0"),
            _test("half", "assert abs(ngram_overlap(['a','b','c'], ['x','a','b'], 2) - 0.5) < 1e-9"),
        ],
        "hints": ["Use tuple(query[i:i+k]).", "Denominator is the number of query k-grams."],
        "difficulty": "beginner",
        "reference_solution": """def ngram_overlap(query, corpus, k):
    q = {tuple(query[i:i+k]) for i in range(len(query)-k+1)}
    c = {tuple(corpus[i:i+k]) for i in range(len(corpus)-k+1)}
    return len(q & c) / len(q) if q else 0.0
""",
    },
    "agent-evaluation-harness": {
        "title": "Compound success probability",
        "prompt": "Given per-step success probabilities, return the probability that all steps succeed. An empty trajectory has success probability 1.0.",
        "function_name": "chain_success",
        "starter_code": """def chain_success(step_probs):
    result = 1.0
    # TODO
    return result
""",
        "hidden_tests": [
            _test("two_steps", "assert abs(chain_success([0.9,0.9]) - 0.81) < 1e-9"),
            _test("empty", "assert chain_success([]) == 1.0"),
            _test("long_horizon", "assert abs(chain_success([0.99]*100) - 0.99**100) < 1e-12"),
        ],
        "hints": ["Multiply the probabilities."],
        "difficulty": "beginner",
        "reference_solution": """def chain_success(step_probs):
    result = 1.0
    for p in step_probs:
        result *= p
    return result
""",
    },
    "production-eval-infrastructure": {
        "title": "Bonferroni correction",
        "prompt": "Return the per-comparison alpha needed to keep family-wise error at alpha across m independent comparisons.",
        "function_name": "bonferroni_alpha",
        "starter_code": """def bonferroni_alpha(alpha, m):
    # TODO
    return alpha
""",
        "hidden_tests": [
            _test("one", "assert abs(bonferroni_alpha(0.05,1) - 0.05) < 1e-12"),
            _test("twenty", "assert abs(bonferroni_alpha(0.05,20) - 0.0025) < 1e-12"),
        ],
        "hints": ["Divide alpha by m."],
        "difficulty": "beginner",
        "reference_solution": "def bonferroni_alpha(alpha, m):\n    return alpha / m\n",
    },
    "probability-and-expectation": {
        "title": "Monte Carlo running mean",
        "prompt": "Given a zero-argument sampler and a sample count n, return a list of length n where element i is the mean of the first i+1 samples.",
        "function_name": "monte_carlo_mean",
        "starter_code": """def monte_carlo_mean(sample_fn, n):
    running = []
    total = 0.0
    # TODO
    return running
""",
        "hidden_tests": [
            _test("constant", "r = monte_carlo_mean(lambda: 1.0, 3); assert r == [1.0,1.0,1.0], r"),
            _test("alternating", """
vals = iter([0.0, 2.0])
r = monte_carlo_mean(lambda: next(vals), 2)
assert r == [0.0, 1.0], r
"""),
        ],
        "hints": ["Accumulate total, then append total/(i+1)."],
        "difficulty": "beginner",
        "reference_solution": """def monte_carlo_mean(sample_fn, n):
    running, total = [], 0.0
    for i in range(n):
        total += sample_fn()
        running.append(total / (i + 1))
    return running
""",
    },
    "gradient-descent-from-scratch": {
        "title": "Numerical gradient check",
        "prompt": "Implement the central-difference approximation of the derivative of f at x: (f(x+eps)-f(x-eps))/(2*eps).",
        "function_name": "numeric_grad",
        "starter_code": """def numeric_grad(f, x, eps=1e-5):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("quadratic", "assert abs(numeric_grad(lambda x: x*x, 3.0) - 6.0) < 1e-4"),
            _test("sine", "import math; assert abs(numeric_grad(math.sin, 0.0) - 1.0) < 1e-5"),
            _test("linear", "assert abs(numeric_grad(lambda x: 4*x + 1, -2.0) - 4.0) < 1e-4"),
        ],
        "hints": ["Use the central difference, not a forward difference.", "Import math is allowed."],
        "difficulty": "beginner",
        "reference_solution": "def numeric_grad(f, x, eps=1e-5):\n    return (f(x + eps) - f(x - eps)) / (2 * eps)\n",
    },
    "mdps-and-bellman-equations": {
        "title": "One Bellman expectation sweep",
        "prompt": "P[s][a] is a list of (probability, next_state) pairs; R[s][a] is the matching list of rewards. With a uniform policy, return the Bellman expectation value of state s.",
        "function_name": "bellman_expectation",
        "starter_code": """def bellman_expectation(V, s, P, R, gamma):
    # TODO: uniform average over actions
    return 0.0
""",
        "hidden_tests": [
            _test("single_action", """
v = bellman_expectation([0.0,0.0], 0, [[[(1.0,1)]]], [[[1.0]]], 0.9)
assert abs(v - 1.0) < 1e-9, v
"""),
            _test("two_actions", """
P = [[[(1.0,1)], [(1.0,0)]]]
R = [[[1.0], [2.0]]]
v = bellman_expectation([0.0,5.0], 0, P, R, 0.0)
assert abs(v - 1.5) < 1e-9, v
"""),
            _test("discount", """
v = bellman_expectation([0.0,5.0], 0, [[[(1.0,1)]]], [[[1.0]]], 0.5)
assert abs(v - 3.5) < 1e-9, v
"""),
        ],
        "hints": ["Average over actions after summing over next states."],
        "difficulty": "intermediate",
        "reference_solution": """def bellman_expectation(V, s, P, R, gamma):
    total = 0.0
    actions = P[s]
    for a in range(len(actions)):
        for prob, s2 in actions[a]:
            total += (1.0/len(actions)) * prob * (R[s][a][0] + gamma * V[s2])
    return total
""",
    },
    "exploration-vs-exploitation": {
        "title": "Epsilon-greedy action selection",
        "prompt": "Given action estimates, epsilon, a uniform random draw and a random action index, return epsilon-greedy action. Explore when random_value < epsilon.",
        "function_name": "epsilon_greedy",
        "starter_code": """def epsilon_greedy(estimates, epsilon, random_value, random_index):
    # TODO
    return 0
""",
        "hidden_tests": [
            _test("greedy", "assert epsilon_greedy([0.1,0.9,0.5], 0.0, 0.99, 0) == 1"),
            _test("explore", "assert epsilon_greedy([0.1,0.9,0.5], 1.0, 0.01, 2) == 2"),
            _test("threshold", "assert epsilon_greedy([0.1,0.9,0.5], 0.5, 0.7, 0) == 1"),
        ],
        "hints": ["max(range(len(estimates)), key=lambda i: estimates[i])."],
        "difficulty": "beginner",
        "reference_solution": """def epsilon_greedy(estimates, epsilon, random_value, random_index):
    if random_value < epsilon:
        return random_index
    return max(range(len(estimates)), key=lambda i: estimates[i])
""",
    },
    "dynamic-programming": {
        "title": "Value iteration sweep",
        "prompt": "transitions[s][a] is a list of (probability, next_state) pairs; rewards[s][a] holds matching rewards. Apply one Bellman optimality sweep and return the new value list.",
        "function_name": "value_iteration_sweep",
        "starter_code": """def value_iteration_sweep(V, gamma, transitions, rewards):
    new_V = [0.0] * len(transitions)
    # TODO: Bellman optimality update for each state
    return new_V
""",
        "hidden_tests": [
            _test("single", """
T = [[[(1.0,1)]], [[(1.0,0)]]]
R = [[[1.0]], [[0.0]]]
V = value_iteration_sweep([0.0,0.0], 0.9, T, R)
assert abs(V[0]-1.0) < 1e-9 and V[1] == 0.0, V
"""),
            _test("two_actions", """
T = [[[(1.0,1)],[(1.0,0)]], [[(1.0,1)]]]
R = [[[1.0],[2.0]], [[0.0]]]
V = value_iteration_sweep([0.0,5.0], 0.5, T, R)
assert abs(V[0]-3.5) < 1e-9, V
"""),
        ],
        "hints": ["Take max over actions of the expected return."],
        "difficulty": "intermediate",
        "reference_solution": """def value_iteration_sweep(V, gamma, transitions, rewards):
    new_V = [0.0] * len(transitions)
    for s in range(len(transitions)):
        best = float('-inf')
        for a in range(len(transitions[s])):
            value = 0.0
            for i, (prob, s2) in enumerate(transitions[s][a]):
                value += prob * (rewards[s][a][i] + gamma * V[s2])
            best = max(best, value)
        new_V[s] = best
    return new_V
""",
    },
    "q-learning-and-sarsa": {
        "title": "Q-learning update",
        "prompt": "Perform one Q-learning update on Q (a list of lists). Use max(Q[s2]) for the target and return Q.",
        "function_name": "q_learning_update",
        "starter_code": """def q_learning_update(Q, s, a, r, s2, alpha, gamma):
    # TODO
    return Q
""",
        "hidden_tests": [
            _test("first_update", """
Q = [[0.0,0.0],[0.0,0.0]]
Q = q_learning_update(Q, 0, 0, 1.0, 1, 0.5, 0.9)
assert abs(Q[0][0] - 0.5) < 1e-9, Q
"""),
            _test("second_update", """
Q = [[0.5,0.0],[2.0,0.0]]
Q = q_learning_update(Q, 0, 0, 0.0, 1, 0.5, 0.9)
assert abs(Q[0][0] - 1.15) < 1e-9, Q
"""),
        ],
        "hints": ["delta = r + gamma*max(Q[s2]) - Q[s][a]."],
        "difficulty": "intermediate",
        "reference_solution": """def q_learning_update(Q, s, a, r, s2, alpha, gamma):
    Q[s][a] += alpha * (r + gamma * max(Q[s2]) - Q[s][a])
    return Q
""",
    },
    "bradley-terry-reward-models": {
        "title": "Bradley-Terry preference probability",
        "prompt": "Return sigmoid(score_chosen - score_rejected).",
        "function_name": "bt_probability",
        "starter_code": """import math

def bt_probability(score_chosen, score_rejected):
    # TODO
    return 0.5
""",
        "hidden_tests": [
            _test("tie", "assert abs(bt_probability(1.0,1.0) - 0.5) < 1e-9"),
            _test("strong", "assert abs(bt_probability(2.0,0.0) - 0.880797) < 1e-4"),
            _test("negative", "assert bt_probability(0.0,2.0) < 0.2"),
        ],
        "hints": ["sigma(z) = 1/(1+exp(-z))."],
        "difficulty": "beginner",
        "reference_solution": """import math
def bt_probability(score_chosen, score_rejected):
    z = score_chosen - score_rejected
    return 1.0 / (1.0 + math.exp(-max(-20, min(20, z))))
""",
    },
    "reward-hacking": {
        "title": "Measure reward overoptimisation",
        "prompt": "Given a list of true rewards over increasing optimisation pressure, return max(true_rewards) - true_rewards[-1].",
        "function_name": "overoptimisation_drop",
        "starter_code": """def overoptimisation_drop(true_rewards):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("peak_then_drop", "assert abs(overoptimisation_drop([1.0,2.0,3.0,1.0]) - 2.0) < 1e-9"),
            _test("monotonic", "assert overoptimisation_drop([1.0,2.0,3.0]) == 0.0"),
        ],
        "hints": ["max() and indexing [-1]."],
        "difficulty": "beginner",
        "reference_solution": "def overoptimisation_drop(true_rewards):\n    return max(true_rewards) - true_rewards[-1]\n",
    },
    "dpo-from-scratch": {
        "title": "DPO loss from scratch",
        "prompt": "Return -log sigmoid(beta*((chosen-ref_chosen) - (rejected-ref_rejected))). Use math.log and math.exp; clip the margin to [-20, 20].",
        "function_name": "dpo_loss",
        "starter_code": """import math

def dpo_loss(chosen, rejected, ref_chosen, ref_rejected, beta):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("zero_margin", "assert abs(dpo_loss(0,0,0,0,0.1) - math.log(2)) < 1e-9"),
            _test("preferred", "assert dpo_loss(5.0,0.0,0.0,0.0,1.0) < 0.01"),
            _test("dispreferred", "assert dpo_loss(0.0,5.0,0.0,0.0,1.0) > 4.0"),
        ],
        "hints": ["margin = beta*((chosen-ref_chosen)-(rejected-ref_rejected))."],
        "difficulty": "intermediate",
        "reference_solution": """import math
def dpo_loss(chosen, rejected, ref_chosen, ref_rejected, beta):
    margin = max(-20.0, min(20.0, beta*((chosen-ref_chosen)-(rejected-ref_rejected))))
    return -math.log(1.0/(1.0+math.exp(-margin)))
""",
    },
    "sft-and-lora": {
        "title": "LoRA parameter count",
        "prompt": "Return the number of trainable parameters for a LoRA update with rank r applied to a d-by-k matrix.",
        "function_name": "lora_param_count",
        "starter_code": """def lora_param_count(d, k, r):
    # TODO
    return 0
""",
        "hidden_tests": [
            _test("square", "assert lora_param_count(4096,4096,16) == 16*(4096+4096)"),
            _test("rectangular", "assert lora_param_count(100,50,4) == 600"),
        ],
        "hints": ["B is d by r, A is r by k."],
        "difficulty": "beginner",
        "reference_solution": "def lora_param_count(d, k, r):\n    return r * (d + k)\n",
    },
    "ppo-kl-and-gae": {
        "title": "PPO clipped surrogate",
        "prompt": "Return min(ratio*advantage, clip(ratio, 1-eps, 1+eps)*advantage).",
        "function_name": "ppo_clip_objective",
        "starter_code": """def ppo_clip_objective(ratio, advantage, epsilon):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("positive_clipped", "assert abs(ppo_clip_objective(1.5,1.0,0.2) - 1.2) < 1e-9"),
            _test("negative_clipped", "assert abs(ppo_clip_objective(0.5,-1.0,0.2) - (-0.8)) < 1e-9"),
            _test("unclipped", "assert abs(ppo_clip_objective(1.1,2.0,0.2) - 2.2) < 1e-9"),
        ],
        "hints": ["Use min() with the clipped ratio 1-eps to 1+eps."],
        "difficulty": "intermediate",
        "reference_solution": """def ppo_clip_objective(ratio, advantage, epsilon):
    clipped = max(1-epsilon, min(1+epsilon, ratio))
    return min(ratio*advantage, clipped*advantage)
""",
    },
    "dqn-and-policy-gradients": {
        "title": "One-step TD target",
        "prompt": "Return the one-step temporal-difference target r + gamma * next_q.",
        "function_name": "td_target",
        "starter_code": """def td_target(r, gamma, next_q):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("basic", "assert abs(td_target(1.0,0.9,2.0) - 2.8) < 1e-9"),
            _test("terminal", "assert abs(td_target(1.0,0.0,100.0) - 1.0) < 1e-9"),
        ],
        "hints": ["Multiply gamma by next_q and add r."],
        "difficulty": "beginner",
        "reference_solution": "def td_target(r, gamma, next_q):\n    return r + gamma * next_q\n",
    },
    "verifiable-rewards-and-grpo": {
        "title": "pass@k estimator",
        "prompt": "Given n total samples, k_c correct samples and k draws, return 1 - C(n-k_c, k)/C(n, k). Return 0.0 when impossible.",
        "function_name": "pass_at_k",
        "starter_code": """import math

def pass_at_k(n, k_c, k):
    # TODO
    return 0.0
""",
        "hidden_tests": [
            _test("one_of_ten", "assert abs(pass_at_k(10,1,1) - 0.1) < 1e-9"),
            _test("none_correct", "assert pass_at_k(10,0,3) == 0.0"),
            _test("all_correct", "assert abs(pass_at_k(10,10,3) - 1.0) < 1e-9"),
        ],
        "hints": ["Use math.comb; if k > n - k_c return 1.0."],
        "difficulty": "intermediate",
        "reference_solution": """import math
def pass_at_k(n, k_c, k):
    if n - k_c < k:
        return 1.0
    return 1.0 - math.comb(n - k_c, k) / math.comb(n, k)
""",
    },
}

TRACKS: list[dict[str, Any]] = [
    {
        "slug": "evaluation-engineering", "title": "Track A — Evaluation Engineering",
        "description": "Measurement, statistics, LLM judges, agent harnesses, benchmarks and production evaluation infrastructure.",
        "color": "#7c9cf5",
        "modules": [
            {"slug": "foundations", "title": "Module 1 — Foundations of AI Evaluation", "description": "Metrics, uncertainty and trustworthy measurement.", "lessons": [
                ("what-is-ai-evaluation", "What is AI evaluation?", "none", 25, None),
                ("metrics-from-scratch", "Evaluation metrics from scratch", "confusion_matrix", 35, "metrics-from-scratch"),
                ("statistical-significance", "Statistical significance and comparison", "confidence_intervals", 40, "statistical-significance"),
            ]},
            {"slug": "llm-evaluation", "title": "Module 2 — LLM Evaluation", "description": "Judges, bias, calibration and pairwise preference evaluation.", "lessons": [
                ("llm-as-a-judge", "LLM-as-a-Judge and its biases", "judge_bias", 45, "llm-as-a-judge"),
                ("benchmark-engineering", "Benchmark engineering and contamination", "per_case_table", 35, "benchmark-engineering"),
            ]},
            {"slug": "agent-evaluation", "title": "Module 3 — Agent Evaluation", "description": "Trajectories, tool use and long-horizon reliability.", "lessons": [
                ("agent-evaluation-harness", "Agent evaluation harness design", "trajectory", 40, "agent-evaluation-harness"),
            ]},
            {"slug": "eval-infrastructure", "title": "Module 4 — Evaluation Infrastructure", "description": "Pipelines, versioning, regression gates and observability.", "lessons": [
                ("production-eval-infrastructure", "Production evaluation infrastructure", "dashboard", 30, "production-eval-infrastructure"),
            ]},
        ],
    },
    {
        "slug": "reinforcement-learning", "title": "Track B — Reinforcement Learning",
        "description": "Probability, MDPs, dynamic programming, tabular control and deep RL foundations.",
        "color": "#5cc8a6",
        "modules": [
            {"slug": "math-foundations", "title": "Module 1 — Mathematical Foundations", "description": "Expectation, variance, optimisation and stochastic processes.", "lessons": [
                ("probability-and-expectation", "Probability and Monte Carlo expectation", "monte_carlo", 35, "probability-and-expectation"),
                ("gradient-descent-from-scratch", "Gradient descent from scratch", "gd_path", 30, "gradient-descent-from-scratch"),
            ]},
            {"slug": "rl-fundamentals", "title": "Module 2 — RL Fundamentals", "description": "MDPs, Bellman equations and the exploration dilemma.", "lessons": [
                ("mdps-and-bellman-equations", "MDPs and Bellman equations", "q_heatmap", 45, "mdps-and-bellman-equations"),
                ("exploration-vs-exploitation", "Exploration vs exploitation", "bandit_curves", 40, "exploration-vs-exploitation"),
            ]},
            {"slug": "classical-rl", "title": "Module 3 — Classical RL Algorithms", "description": "Dynamic programming and temporal-difference control.", "lessons": [
                ("dynamic-programming", "Dynamic programming: value and policy iteration", "q_heatmap", 40, "dynamic-programming"),
                ("q-learning-and-sarsa", "Q-learning, SARSA and Expected SARSA", "trajectory", 45, "q-learning-and-sarsa"),
            ]},
            {"slug": "deep-rl", "title": "Module 4 — Deep Reinforcement Learning", "description": "Function approximation, DQN families and policy optimisation.", "lessons": [
                ("dqn-and-policy-gradients", "DQN, policy gradients and PPO", "ppo_clip", 60, "dqn-and-policy-gradients"),
            ]},
            {"slug": "advanced-rl", "title": "Module 5 — Advanced RL", "description": "Offline, model-based, hierarchical and safe RL.", "lessons": []},
        ],
    },
    {
        "slug": "rlhf-post-training", "title": "Track C — RLHF & LLM Post-Training",
        "description": "SFT, preference learning, RLHF, DPO-family algorithms and reasoning models.",
        "color": "#d6a15c",
        "modules": [
            {"slug": "sft", "title": "Module 1 — Supervised Fine-Tuning", "description": "Instruction tuning, tokenisation and LoRA.", "lessons": [
                ("sft-and-lora", "Supervised fine-tuning and LoRA", "rlhf_flow", 40, "sft-and-lora"),
            ]},
            {"slug": "preference-learning", "title": "Module 2 — Human Feedback and Preference Learning", "description": "Pairwise data, reward models and reward hacking.", "lessons": [
                ("bradley-terry-reward-models", "Bradley-Terry reward models", "preference_curve", 45, "bradley-terry-reward-models"),
                ("reward-hacking", "Reward hacking and overoptimisation", "reward_hacking", 40, "reward-hacking"),
            ]},
            {"slug": "rlhf-algorithms", "title": "Module 3 — RLHF Algorithms", "description": "Reward models, PPO, KL regularisation and GAE.", "lessons": [
                ("ppo-kl-and-gae", "PPO, KL regularisation and GAE", "ppo_clip", 50, "ppo-kl-and-gae"),
            ]},
            {"slug": "modern-preference-optimization", "title": "Module 4 — Modern Preference Optimization", "description": "DPO and its variants.", "lessons": [
                ("dpo-from-scratch", "DPO from scratch", "dpo_shift", 50, "dpo-from-scratch"),
            ]},
            {"slug": "reasoning-models", "title": "Module 5 — Reasoning Models and RL", "description": "Verifiable rewards, outcome/process supervision and GRPO.", "lessons": [
                ("verifiable-rewards-and-grpo", "Verifiable rewards and GRPO", "rlhf_flow", 45, "verifiable-rewards-and-grpo"),
            ]},
        ],
    },
]


def seed_curriculum(db: Session) -> None:
    if db.query(Lesson).count() > 0:
        return
    for t_order, track_spec in enumerate(TRACKS):
        track = Track(
            slug=track_spec["slug"], title=track_spec["title"],
            description=track_spec["description"], color=track_spec["color"], order_index=t_order,
        )
        db.add(track)
        db.flush()
        for m_order, module_spec in enumerate(track_spec["modules"]):
            status = "active" if module_spec["lessons"] else "planned"
            module = Module(
                track_id=track.id, slug=module_spec["slug"], title=module_spec["title"],
                description=module_spec["description"], order_index=m_order, status=status,
            )
            db.add(module)
            db.flush()
            for l_order, (slug, title, visual, minutes, exercise_key) in enumerate(module_spec["lessons"]):
                path = LESSONS / f"{slug}.md"
                content = path.read_text(encoding="utf-8") if path.exists() else "## Concept\n\nContent in preparation."
                lesson = Lesson(
                    module_id=module.id, slug=slug, title=title, order_index=l_order,
                    content_markdown=content, visual_type=visual, estimated_minutes=minutes,
                    prerequisites=[], status="active" if path.exists() else "planned",
                )
                db.add(lesson)
                db.flush()
                if exercise_key and exercise_key in EXERCISES:
                    spec = EXERCISES[exercise_key]
                    db.add(Exercise(
                        lesson_id=lesson.id, slug=exercise_key, title=spec["title"],
                        prompt=spec["prompt"], starter_code=spec["starter_code"],
                        function_name=spec["function_name"], hidden_tests=spec["hidden_tests"],
                        reference_solution=spec["reference_solution"], hints=spec["hints"],
                        difficulty=spec["difficulty"],
                    ))
    db.commit()


def seed_deep_curriculum(db: Session) -> None:
    """Additively seed the full topic-by-topic curriculum generated by scripts/build_deep_content.py.

    Existing lessons are never overwritten, so learner evidence remains stable
    across content expansions.
    """
    path = CONTENT / "deep_curriculum.json"
    if not path.exists():
        return
    for spec in json.loads(path.read_text(encoding="utf-8")):
        track = db.query(Track).filter(Track.slug == spec["track"]).first()
        if track is None:
            continue
        module = db.query(Module).filter(Module.track_id == track.id, Module.slug == spec["slug"]).first()
        if module is None:
            module = Module(
                track_id=track.id, slug=spec["slug"], title=spec["title"],
                description=spec["description"], order_index=100, status="active",
            )
            db.add(module)
            db.flush()
        else:
            module.status = "active"
            if not module.description:
                module.description = spec["description"]
        for entry in spec["lessons"]:
            if db.query(Lesson).filter(Lesson.module_id == module.id, Lesson.slug == entry["slug"]).first():
                continue
            markdown_path = LESSONS / entry["markdown_file"]
            if not markdown_path.exists():
                continue
            db.add(Lesson(
                module_id=module.id, slug=entry["slug"], title=entry["title"],
                order_index=100 + spec["lessons"].index(entry),
                content_markdown=markdown_path.read_text(encoding="utf-8"),
                visual_type=entry["visual_type"], prerequisites=[],
                estimated_minutes=entry["estimated_minutes"], status="active",
            ))
    db.commit()


def seed_deep_dives(db: Session) -> None:
    """Additively seed long-form deep-dive lessons."""
    path = CONTENT / "deep_dives.json"
    if not path.exists():
        return
    for spec in json.loads(path.read_text(encoding="utf-8")):
        track = db.query(Track).filter(Track.slug == spec["track"]).first()
        if track is None:
            continue
        module = db.query(Module).filter(Module.track_id == track.id, Module.slug == spec["slug"]).first()
        if module is None:
            module = Module(
                track_id=track.id, slug=spec["slug"], title=spec["title"],
                description=spec["description"], order_index=200, status="active",
            )
            db.add(module)
            db.flush()
        for entry in spec["lessons"]:
            if db.query(Lesson).filter(Lesson.module_id == module.id, Lesson.slug == entry["slug"]).first():
                continue
            markdown_path = LESSONS / entry["markdown_file"]
            if not markdown_path.exists():
                continue
            db.add(Lesson(
                module_id=module.id, slug=entry["slug"], title=entry["title"],
                order_index=200 + spec["lessons"].index(entry),
                content_markdown=markdown_path.read_text(encoding="utf-8"),
                visual_type=entry["visual_type"], prerequisites=[],
                estimated_minutes=entry["estimated_minutes"], status="active",
            ))
    db.commit()


def seed_datasets(db: Session) -> None:
    if db.query(Dataset).count() > 0:
        return
    for slug, spec in DATASETS.items():
        db.add(Dataset(
            slug=slug, version="v1", kind=spec["kind"], description=spec["description"],
            size=len(spec["items"]), checksum=checksum(spec["items"]), items=spec["items"],
        ))
    db.commit()


def seed_papers(db: Session) -> None:
    if db.query(Paper).count() > 0:
        return
    path = CONTENT / "papers.json"
    for record in json.loads(path.read_text(encoding="utf-8")):
        record = dict(record)
        record["math_foundations"] = record.pop("math", "")
        db.add(Paper(**record))
    db.commit()


def seed_projects(db: Session) -> None:
    if db.query(Project).count() > 0:
        return
    path = CONTENT / "projects.json"
    for record in json.loads(path.read_text(encoding="utf-8")):
        db.add(Project(**record))
    db.commit()


def seed_university_units(db: Session) -> None:
    path = CONTENT / "university_units.json"
    if not path.exists():
        return
    records = json.loads(path.read_text(encoding="utf-8"))
    existing = {r[0] for r in db.query(UniversityUnit.id).all()}
    existing_edges = {(r[0], r[1], r[2]) for r in db.query(UniversityEdge.source_id, UniversityEdge.target_id, UniversityEdge.kind).all()}
    for record in records:
        if record["id"] in existing:
            continue
        db.add(UniversityUnit(**record))
        for prereq in record.get("prerequisites", []):
            edge = (prereq, record["id"], "prerequisite")
            if edge not in existing_edges:
                db.add(UniversityEdge(source_id=prereq, target_id=record["id"], kind="prerequisite"))
                existing_edges.add(edge)
    db.commit()


def seed_first_principles(db: Session) -> None:
    path = CONTENT / "first_principles.json"
    if not path.exists():
        return
    track = db.query(Track).filter(Track.slug == "first-principles").first()
    if track is None:
        track = Track(
            slug="first-principles", title="Track 0 — First Principles", order_index=-1,
            description="Start here. Every idea is built from everyday examples with no assumed mathematics.",
            color="#ffffff",
        )
        db.add(track)
        db.flush()
    for spec in json.loads(path.read_text(encoding="utf-8")):
        module = db.query(Module).filter(Module.track_id == track.id, Module.slug == spec["slug"]).first()
        if module is None:
            module = Module(
                track_id=track.id, slug=spec["slug"], title=spec["title"],
                description=spec["description"], order_index=0, status="active",
            )
            db.add(module)
            db.flush()
        for entry in spec["lessons"]:
            if db.query(Lesson).filter(Lesson.module_id == module.id, Lesson.slug == entry["slug"]).first():
                continue
            markdown_path = LESSONS / entry["markdown_file"]
            if not markdown_path.exists():
                continue
            db.add(Lesson(
                module_id=module.id, slug=entry["slug"], title=entry["title"],
                order_index=spec["lessons"].index(entry),
                content_markdown=markdown_path.read_text(encoding="utf-8"),
                visual_type=entry["visual_type"], prerequisites=[],
                estimated_minutes=entry["estimated_minutes"], status="active",
            ))
    db.commit()


def seed_tasks(db: Session) -> None:
    if db.query(Task).count() > 0:
        return
    path = CONTENT / "tasks.json"
    curated = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    from .content.task_generator import generate_tasks

    # Exactly 10,000 tasks: curated backlog first, then deterministic
    # algorithm × environment × engineering-operation combinations.
    generated = list(generate_tasks(max(0, 10_000 - len(curated))))
    for record in curated + generated:
        db.add(Task(**record))
    db.commit()


def seed_all() -> None:
    init_db()
    db = SessionLocal()
    try:
        seed_curriculum(db)
        seed_university_units(db)
        seed_first_principles(db)
        seed_deep_curriculum(db)
        seed_deep_dives(db)
        seed_datasets(db)
        seed_papers(db)
        seed_projects(db)
        seed_tasks(db)
    finally:
        db.close()
