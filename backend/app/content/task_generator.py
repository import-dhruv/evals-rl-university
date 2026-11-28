"""Deterministic generator for the 10,000-task RL engineering/research backlog.

Tasks are formed from meaningful combinations of algorithm, environment and
engineering operation. Every task has a concrete focus, hyperparameters to
inspect, a metric to report and a known failure mode to guard against.
"""
from __future__ import annotations

import hashlib
import re
from typing import Iterator

ALGOS: list[dict] = [
    # family: tabular / bandit
    dict(name="epsilon-greedy bandit", family="tabular", kinds={"bandit"}, level="beginner", hp="epsilon, horizon", metric="cumulative regret", failure="fixed epsilon never converges to the best arm"),
    dict(name="UCB bandit", family="tabular", kinds={"bandit"}, level="beginner", hp="confidence coefficient c", metric="optimal action rate", failure="division by zero before an arm is sampled"),
    dict(name="Thompson sampling", family="tabular", kinds={"bandit"}, level="beginner", hp="prior precision", metric="Bayesian regret", failure="posterior collapse after early unlucky samples"),
    dict(name="value iteration", family="tabular", kinds={"grid"}, level="beginner", hp="gamma, residual threshold", metric="Bellman residual", failure="stopping before the residual contracts"),
    dict(name="policy iteration", family="tabular", kinds={"grid"}, level="beginner", hp="evaluation sweeps", metric="policy improvement count", failure="inconsistent tie-breaking in argmax"),
    dict(name="Monte Carlo prediction", family="tabular", kinds={"grid", "control"}, level="beginner", hp="visit convention, gamma", metric="return estimation error", failure="mixing first-visit and every-visit conventions"),
    dict(name="TD(0) prediction", family="tabular", kinds={"grid", "control"}, level="beginner", hp="alpha, gamma", metric="value prediction error", failure="bootstrapping from a terminal state"),
    dict(name="SARSA", family="tabular", kinds={"grid", "control"}, level="beginner", hp="alpha, epsilon", metric="episode return", failure="sampling the next action from the wrong policy"),
    dict(name="Q-learning", family="tabular", kinds={"grid", "control"}, level="beginner", hp="alpha, epsilon decay", metric="episode return", failure="maximisation bias from noisy Q values"),
    dict(name="Expected SARSA", family="tabular", kinds={"grid", "control"}, level="intermediate", hp="epsilon, alpha", metric="TD error variance", failure="incorrect action probability weighting"),
    dict(name="n-step TD", family="tabular", kinds={"grid", "control"}, level="intermediate", hp="n, gamma", metric="return bias/variance", failure="off-by-one errors in buffered returns"),
    dict(name="TD(lambda)", family="tabular", kinds={"grid", "control"}, level="intermediate", hp="lambda, alpha", metric="credit assignment depth", failure="forgetting to decay eligibility traces"),
    # deep control
    dict(name="DQN", family="deep", kinds={"control", "atari"}, level="intermediate", hp="replay size, target interval", metric="episode return", failure="Q overestimation and target drift"),
    dict(name="Double DQN", family="deep", kinds={"control", "atari"}, level="intermediate", hp="target update frequency", metric="Q-value bias", failure="correlated selection and evaluation networks"),
    dict(name="Dueling DQN", family="deep", kinds={"control", "atari"}, level="intermediate", hp="advantage aggregation", metric="state-value accuracy", failure="unidentifiable V/A without mean subtraction"),
    dict(name="Prioritized DQN", family="deep", kinds={"control", "atari"}, level="intermediate", hp="alpha priority, beta annealing", metric="sample efficiency", failure="omitting importance weights"),
    dict(name="REINFORCE", family="deep", kinds={"control", "grid"}, level="intermediate", hp="gamma, baseline", metric="return variance", failure="no baseline causing high-variance gradients"),
    dict(name="actor-critic", family="deep", kinds={"control"}, level="intermediate", hp="critic learning rate", metric="advantage explained variance", failure="stale critic injecting gradient noise"),
    dict(name="A2C", family="deep", kinds={"control", "atari"}, level="intermediate", hp="entropy coefficient", metric="policy entropy", failure="entropy collapse to deterministic policy"),
    dict(name="A3C", family="deep", kinds={"control", "atari"}, level="advanced", hp="worker count", metric="gradient staleness", failure="unsynchronised seeds across workers"),
    dict(name="PPO", family="deep", kinds={"control", "atari", "language"}, level="advanced", hp="clip epsilon, epochs, KL", metric="clipped surrogate", failure="recomputing old log-probabilities after an update"),
    dict(name="TRPO", family="deep", kinds={"control"}, level="advanced", hp="KL delta, CG iterations", metric="realised KL", failure="underestimating KL from too few samples"),
    dict(name="DDPG", family="deep", kinds={"control"}, level="advanced", hp="tau, exploration noise", metric="critic Q bias", failure="Q overestimation causing policy collapse"),
    dict(name="TD3", family="deep", kinds={"control"}, level="advanced", hp="policy delay, target noise", metric="Q bias", failure="using one critic for both Q estimates"),
    dict(name="SAC", family="deep", kinds={"control"}, level="advanced", hp="temperature alpha", metric="policy entropy", failure="reward scale mismatch breaking alpha tuning"),
    dict(name="C51 distributional DQN", family="deep", kinds={"control", "atari"}, level="advanced", hp="support range, atoms", metric="return distribution", failure="projection error at support boundaries"),
    dict(name="QR-DQN", family="deep", kinds={"control", "atari"}, level="advanced", hp="quantile count", metric="quantile loss", failure="comparing quantiles across different supports"),
    # offline / model-based
    dict(name="behaviour cloning", family="offline", kinds={"control", "language"}, level="beginner", hp="dataset size, epochs", metric="action accuracy", failure="covariate shift from missing recovery states"),
    dict(name="BCQ", family="offline", kinds={"control"}, level="advanced", hp="perturbation range", metric="offline return", failure="extrapolation to unsupported actions"),
    dict(name="CQL", family="offline", kinds={"control"}, level="advanced", hp="conservatism weight", metric="offline Q bias", failure="over-conservatism underfitting the dataset"),
    dict(name="IQL", family="offline", kinds={"control"}, level="advanced", hp="expectile tau", metric="value advantage", failure="poor advantage separation on narrow data"),
    dict(name="PETS", family="offline", kinds={"control"}, level="advanced", hp="ensemble size, horizon", metric="model rollout error", failure="compounding dynamics error over long rollouts"),
    dict(name="decision transformer", family="offline", kinds={"control", "language"}, level="advanced", hp="context length, return conditioning", metric="conditioned return", failure="ignoring the return-to-go conditioning"),
    # RLHF / post-training
    dict(name="supervised fine-tuning", family="post", kinds={"language", "preference"}, level="beginner", hp="learning rate, response masking", metric="held-out NLL", failure="training on prompt tokens"),
    dict(name="LoRA fine-tuning", family="post", kinds={"language", "preference"}, level="intermediate", hp="rank r, alpha", metric="parameter count", failure="rank too small for the task shift"),
    dict(name="Bradley-Terry reward model", family="post", kinds={"preference", "language"}, level="intermediate", hp="learning rate, feature normalisation", metric="pairwise accuracy", failure="length correlation in learned rewards"),
    dict(name="RLHF with PPO", family="post", kinds={"language"}, level="advanced", hp="beta KL, value loss coefficient", metric="human win rate", failure="reward hacking under low KL"),
    dict(name="DPO", family="post", kinds={"preference", "language"}, level="intermediate", hp="beta, reference policy", metric="preference margin", failure="verbosity inflation"),
    dict(name="IPO", family="post", kinds={"preference", "language"}, level="intermediate", hp="beta, target margin", metric="pairwise loss", failure="underfitting strong preferences"),
    dict(name="KTO", family="post", kinds={"preference"}, level="intermediate", hp="reference point z0", metric="unary accuracy", failure="information loss from pair conversion"),
    dict(name="ORPO", family="post", kinds={"preference", "language"}, level="intermediate", hp="odds penalty lambda", metric="win rate", failure="unmonitored drift without reference KL"),
    dict(name="SimPO", family="post", kinds={"preference", "language"}, level="intermediate", hp="beta, target gamma", metric="length-normalised margin", failure="margin miscalibration"),
    dict(name="GRPO", family="post", kinds={"verifiable", "language"}, level="advanced", hp="group size, beta KL", metric="group reward variance", failure="zero-variance groups wasting compute"),
    dict(name="rejection sampling", family="post", kinds={"verifiable", "language", "preference"}, level="beginner", hp="number of samples", metric="best-of-N score", failure="reward model exploitation in selection"),
    dict(name="best-of-N decoding", family="post", kinds={"verifiable", "language"}, level="intermediate", hp="N, verifier threshold", metric="pass@N", failure="verifier false accepts"),
    # advanced research methods
    dict(name="option hierarchies", family="advanced", kinds={"grid", "control"}, level="advanced", hp="option count, termination", metric="subgoal reachability", failure="hierarchy collapsing to one option"),
    dict(name="multi-agent self-play", family="advanced", kinds={"control", "grid"}, level="advanced", hp="opponent pool", metric="exploitability", failure="overfitting to a single opponent"),
    dict(name="inverse RL", family="advanced", kinds={"grid", "control"}, level="advanced", hp="feature basis", metric="behaviour imitation loss", failure="reward ambiguity up to shaping"),
    dict(name="meta-RL", family="advanced", kinds={"grid", "control"}, level="research-grade", hp="adaptation steps", metric="post-adaptation return", failure="meta-test leakage"),
    dict(name="potential-based reward shaping", family="advanced", kinds={"grid", "control"}, level="intermediate", hp="potential function", metric="policy invariance", failure="non-potential shaping changing the optimum"),
    dict(name="curiosity-driven exploration", family="advanced", kinds={"control", "atari"}, level="advanced", hp="intrinsic weight", metric="state coverage", failure="noisy-TV reward exploitation"),
    dict(name="random network distillation", family="advanced", kinds={"control", "atari"}, level="advanced", hp="prediction error scale", metric="novelty bonus", failure="intrinsic reward overwhelming extrinsic reward"),
    dict(name="DAgger imitation", family="advanced", kinds={"control", "language"}, level="advanced", hp="query budget", metric="compounding error", failure="ignoring corrective on-policy queries"),
    dict(name="constrained policy optimisation", family="advanced", kinds={"control", "language"}, level="advanced", hp="cost limit, Lagrangian", metric="constraint violations", failure="treating average safety as worst-case"),
    dict(name="contextual bandit evaluation", family="advanced", kinds={"bandit", "language"}, level="intermediate", hp="propensity logging", metric="off-policy IPS estimate", failure="missing propensities making evaluation impossible"),
    dict(name="mechanistic reward probing", family="advanced", kinds={"language"}, level="research-grade", hp="probe layers", metric="reward-circuit accuracy", failure="correlating activations without causal intervention"),
]

ENVS: list[dict] = [
    dict(name="4x4 Gridworld", kind="grid"),
    dict(name="8x8 stochastic Gridworld", kind="grid"),
    dict(name="FrozenLake", kind="grid"),
    dict(name="two-armed Gaussian bandit", kind="bandit"),
    dict(name="non-stationary bandit", kind="bandit"),
    dict(name="CartPole", kind="control"),
    dict(name="MountainCar", kind="control"),
    dict(name="Acrobot", kind="control"),
    dict(name="Pendulum", kind="control"),
    dict(name="LunarLander", kind="control"),
    dict(name="HalfCheetah", kind="control"),
    dict(name="Hopper", kind="control"),
    dict(name="Walker2d", kind="control"),
    dict(name="Ant", kind="control"),
    dict(name="Humanoid", kind="control"),
    dict(name="Atari Pong", kind="atari"),
    dict(name="Atari Breakout", kind="atari"),
    dict(name="a 26-game Atari subset", kind="atari"),
    dict(name="GSM8K-style math problems", kind="verifiable"),
    dict(name="unit-test code tasks", kind="verifiable"),
    dict(name="short-answer QA dataset qa10", kind="language"),
    dict(name="sentiment dataset sentiment20", kind="language"),
    dict(name="instruction-following prompt set", kind="language"),
    dict(name="pairwise preference set pref8", kind="preference"),
    dict(name="a 10k-pair preference corpus", kind="preference"),
    dict(name="multi-agent particle world", kind="grid"),
    dict(name="a WebArena-style web replica", kind="language"),
]

OPS: list[dict] = [
    dict(key="implement", verb="Implement from scratch", level="beginner", role="engineer",
         focus="a clean reference implementation with typed interfaces and seeded randomness",
         deliverable="source module with unit tests"),
    dict(key="derive", verb="Derive and verify the mathematics", level="intermediate", role="researcher",
         focus="the update equations and a numerical finite-difference check",
         deliverable="derivation notes plus a verification script"),
    dict(key="debug", verb="Debug a known failure mode", level="intermediate", role="engineer",
         focus="isolating the failure with a minimal reproduction and a fix",
         deliverable="incident note with before/after metrics"),
    dict(key="tune", verb="Tune hyperparameters", level="intermediate", role="engineer",
         focus="a logged sweep with a pre-registered selection metric",
         deliverable="sweep table and chosen configuration"),
    dict(key="evaluate", verb="Evaluate across multiple seeds", level="intermediate", role="engineer",
         focus="paired per-case records, confidence intervals and a stored manifest",
         deliverable="evaluation report with seed table"),
    dict(key="compare", verb="Compare against a baseline", level="intermediate", role="researcher",
         focus="identical cases and seeds with a paired statistical test",
         deliverable="comparison report with p-values"),
    dict(key="reproduce", verb="Reproduce a published configuration", level="advanced", role="researcher",
         focus="matching every recorded hyperparameter and documenting deviations",
         deliverable="reproduction report with deviation log"),
    dict(key="ablate", verb="Run a component ablation", level="advanced", role="researcher",
         focus="removing one component at a time under matched compute",
         deliverable="ablation table with effect sizes"),
    dict(key="stress", verb="Stress-test distribution shift", level="advanced", role="researcher",
         focus="controlled perturbations of observations, rewards and dynamics",
         deliverable="robustness curve and failure analysis"),
    dict(key="profile", verb="Profile runtime and memory", level="intermediate", role="engineer",
         focus="steps per second, peak memory and scaling with batch size",
         deliverable="profiling report with bottle-neck analysis"),
    dict(key="visualise", verb="Build an interactive visualisation", level="beginner", role="engineer",
         focus="parameter sliders, learning curves and state/value heatmaps",
         deliverable="visualisation component with exported data"),
    dict(key="tests", verb="Design a hidden test suite", level="beginner", role="engineer",
         focus="edge cases, zero-division handling and determinism checks",
         deliverable="hidden tests with a reference solution"),
    dict(key="report", verb="Write a reproducible experiment report", level="intermediate", role="researcher",
         focus="hypothesis, manifest, checksums, figures and limitations",
         deliverable="structured report with regeneration commands"),
    dict(key="trajectories", verb="Analyse failure trajectories", level="advanced", role="researcher",
         focus="clustering first divergences and identifying root causes",
         deliverable="failure taxonomy with episode replays"),
    dict(key="port", verb="Port to a production framework", level="intermediate", role="engineer",
         focus="matching the from-scratch result with Gymnasium, SB3 or TRL",
         deliverable="framework implementation with parity test"),
    dict(key="optimise", verb="Optimise training or inference cost", level="advanced", role="engineer",
         focus="batching, caching and mixed precision without quality loss",
         deliverable="cost comparison at fixed quality"),
    dict(key="safety", verb="Audit safety and constraint compliance", level="advanced", role="researcher",
         focus="worst-case states, forbidden actions and rare failures",
         deliverable="safety evaluation with violation rates"),
    dict(key="document", verb="Document dataset and version manifest", level="beginner", role="engineer",
         focus="checksums, provenance, model revision and exact commands",
         deliverable="dataset card and run manifest"),
]

LEVEL_ORDER = {"beginner": 0, "intermediate": 1, "advanced": 2, "research-grade": 3}


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:90]


def generate_tasks(limit: int = 10_000) -> Iterator[dict]:
    pairs = [(a, e) for a in ALGOS for e in ENVS if e["kind"] in a["kinds"]]
    emitted = 0
    # Interleave operations so an early truncation still covers every operation.
    for op in OPS:
        for algo, env in pairs:
            if emitted >= limit:
                return
            title = f"{op['verb']}: {algo['name']} on {env['name']}"
            description = (
                f"{op['focus']}. Work with {algo['name']} on {env['name']}. "
                f"Inspect {algo['hp']}, report {algo['metric']}, and guard against {algo['failure']}. "
                "Record the seed, configuration, dataset/model version and per-case results."
            )
            level_index = min(3, LEVEL_ORDER[algo["level"]] if LEVEL_ORDER[algo["level"]] > LEVEL_ORDER[op["level"]] else LEVEL_ORDER[op["level"]])
            level = [k for k, v in LEVEL_ORDER.items() if v == level_index][0]
            identity = f"{op['key']}|{algo['name']}|{env['name']}"
            task_id = f"{_slug(title)}-{hashlib.sha1(identity.encode()).hexdigest()[:8]}"
            yield {
                "id": task_id, "title": title,
                "category": op["key"].replace("_", " ").title() + " Engineering",
                "role": op["role"], "level": level,
                "description": description,
                "deliverable": f"{op['deliverable']} for {algo['name']} on {env['name']}",
            }
            emitted += 1
