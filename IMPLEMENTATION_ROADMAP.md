# Implementation Roadmap

Phases follow the brief. Status is tracked in `DEVELOPMENT.md`; this file is the plan and acceptance criteria.

## Phase 1 — Foundation (target: complete)
- Repo layout, env-driven config, SQLAlchemy schema, SQLite dev DB.
- Auth: argon2id registration/login, hashed bearer sessions.
- FastAPI app with health check, CORS, structured errors.
- Seeded curriculum skeleton (3 tracks, modules, lessons, exercises), verified paper catalogue, project catalogue.
- Design system: dark research-lab theme, responsive layout, nav with all 12 sections.
- Dashboard with live data (counts from DB, no fabricated numbers).

**Acceptance:** `pytest` passes; frontend builds; all nav destinations render real data or an explicit "planned" state.

## Phase 2 — Learning engine (target: complete)
- Lesson content in Markdown with concept, math, visual, engineering use, code, experiment, failure analysis, references.
- Lesson API returns content + linked exercise + visual spec.
- Sandboxed exercise runner with hidden tests; submissions stored.
- Evidence ledger and competency computation with hard gates.
- Reflection/explanation submissions required for foundational evidence.

**Acceptance:** a learner can register, read a lesson, pass hidden tests, write an explanation, and see competency change.

## Phase 3 — Evals laboratory (partial in this build)
- Metrics from scratch: accuracy/precision/recall/F1/exact match/confusion matrix.
- Significance: bootstrap CI, paired t-test, McNemar.
- Dataset validation pipeline; deterministic inline datasets.
- Judge bias simulator (position/verbosity/self-preference) with interactive parameters.
- Benchmark runner with scores and per-case records.
- LLM-as-a-Judge with real model calls is **planned** (requires API keys/provider integration); the local deterministic judge and calibration math are implemented.

## Phase 4 — RL laboratory (partial in this build)
- Math labs: probability/expectation Monte Carlo, gradient descent, Markov chains.
- Bandits: epsilon-greedy, UCB, Thompson sampling with real multi-seed curves.
- Gridworld + dynamic programming value/policy iteration, Q-learning, SARSA, expected SARSA.
- Visual endpoints: Q-value heatmaps, trajectories, policy improvement, clipping curves.
- Deep RL (DQN/PPO/SAC families) with neural nets: **planned**; documented with derivations and pseudocode in lessons, not claimed as working.

## Phase 5 — RLHF laboratory (partial in this build)
- Bradley-Terry preference model fitted with NumPy; reward hacking/overoptimisation simulation.
- DPO loss and gradient from scratch on a toy preference dataset.
- GRPO/PPO/KTO/IPO/ORPO/SimPO lessons with derivations and comparison tables.
- Full SFT/LoRA/PPO-with-transformers training: **planned** until GPU workers exist.

## Phase 6 — Research laboratory (complete scaffold, curated DB)
- Verified paper records with arXiv links, metadata, problem/method/limitations notes.
- Reproduction workspace per paper: status, notes, deviations, linked experiment, report markdown.
- Honest seeding: only hand/API-verified papers; no invented results.

## Phase 7 — Productionisation (in progress)
- Code sandbox with rlimits, AST allow-list, escape tests.
- Experiment runner abstraction with local and Celery dispatch boundary.
- Docker Compose, CI-ready test commands, security notes.
- Real multi-tenant isolation (gVisor/Firecracker), object storage, GPU workers: **planned**.

## Sequencing rule

Complete the vertical slice (Phase 1 + 2 core) before expanding horizontally. Each subsequent phase adds: content -> lab code -> API -> UI -> tests -> docs update.
