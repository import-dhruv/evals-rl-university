# DEVELOPMENT.md

Living record of what is built, what is honest scaffolding, and what comes next.

**Last updated:** 2026-11-27 (UI revamp + full-topic curriculum expansion)

## Completed features

### Phase 1 — Foundation
- [x] Project directory structure and env-driven configuration (`backend/app/config.py`).
- [x] SQLAlchemy models + SQLite dev database with portable `DATABASE_URL` (`models.py`, `db.py`).
- [x] Argon2id password hashing, hashed bearer-token sessions, auth dependencies (`core/security.py`, `api/auth.py`).
- [x] FastAPI app with CORS, health endpoint, global error handling (`main.py`).
- [x] Seed pipeline for curriculum, papers, and projects (`seed.py`) — idempotent.
- [x] Next.js 14 + TypeScript + shadcn/ui design system (new-york style), Geist Sans/Mono fonts, strict white-and-black monochrome theme (**white primary, black secondary**, grayscale-only charts and accents), white default canvas with dark inversion toggle, and all 16 routes using shadcn primitives (Button, Card, Input, Textarea, Select, Slider, Tabs, Accordion, Badge, Progress, Separator, ScrollArea, Tooltip, Label).
- [x] Dashboard backed by live DB counts.
- [x] All 16 frontend routes implemented and building (overview, paths, three discipline pages, papers, experiments, coding lab, projects, benchmarks, progress, portfolio, login/register, lesson viewer).
- [x] Live HTTP smoke test: register → curriculum → lesson → hidden tests → experiment → evidence → competency; all 13 top-level pages return 200.

### Phase 2 — Learning engine
- [x] Markdown lesson content with concept/math/visual/code/experiment/failure/references structure.
- [x] Full-topic curriculum expansion: **207 lessons across 19 modules** covering every concept listed in the brief (evaluation, agents, benchmarks, infrastructure, RL math/fundamentals/classical/deep/advanced, SFT, preference learning, RLHF, DPO-family, reasoning). Generated from curated authored content by `scripts/build_deep_content.py`; seeded additively so learner evidence is never invalidated.
- [x] Added a **First Principles** track of 16 long-form chapters (2,000+ words each) that build probability, averages, models, gradients, bandits, states, rewards, Bellman equations, TD/Q-learning, neural networks, policy gradients, KL/PPO, preferences/RLHF/DPO/GRPO, evaluation and agent reliability from everyday analogies with no assumed mathematics. Every lesson links to the track.
- [x] Added 18 long-form **deep-dive** lessons (one new module per track) with full derivations, worked numeric examples, implementation checklists, failure analysis and primary references — covering evaluation statistics, judge calibration, benchmark validity, agent reliability, contamination, eval infrastructure, Bellman contraction, MC vs TD, Q-learning bias, the policy gradient theorem, GAE, PPO, the RLHF objective, Bradley–Terry, DPO derivation, the DPO family, GRPO and reward hacking.
- [x] Additional visual endpoint kinds: Monte Carlo running mean and best-of-N curves.
- [x] Curriculum API: tracks -> modules -> lessons -> exercises (hidden tests never exposed).
- [x] Subprocess sandbox with AST allow-list, restricted builtins, rlimits, timeout (`core/sandbox.py`).
- [x] Hidden-test grading with per-test results, stdout capture, attempt history (`core/grader.py`, `api/execution.py`).
- [x] Append-only evidence ledger and gated competency computation (`api/progress.py`).
- [x] Explanation/reflection evidence required alongside passing tests.
- [x] Portfolio report generated from real evidence.
- [x] Task Board: exactly **10,000 tasks** — 105 curated plus 9,895 deterministic combinations of algorithm × environment × engineering operation across 34 categories, with role/level/category/search filters, server-side pagination (100 per page with Load more), per-user status, evidence-required completion, progress summary and a `/tasks` shadcn page in the navigation. Completion writes an evidence record; click-only completion is rejected.

### Phase 3 — Evals laboratory
- [x] Metrics: accuracy, precision, recall, F1, exact match, confusion matrix (`labs/metrics.py`).
- [x] Bootstrap CI, paired t-test, McNemar exact/binomial test (`labs/statistics.py`).
- [x] Dataset validation pipeline and deterministic inline datasets (`labs/datasets.py`).
- [x] Evaluation run endpoint comparing two model output sets with significance tests.
- [x] Judge bias simulator (position, verbosity, self-preference) (`labs/judge.py`).
- [x] Benchmark runner (exact-match + rubric rubric-scored) with per-case persistence.
- [ ] LLM-as-a-Judge via hosted model API (needs provider key) — **planned**.

### Phase 4 — RL laboratory
- [x] Monte Carlo expectation/variance labs; gradient descent with trace (`labs/foundations.py`).
- [x] Markov chain stationary distribution + visualisation data.
- [x] Multi-armed bandit environment; epsilon-greedy, UCB, Thompson sampling (`labs/bandits.py`).
- [x] Gridworld environment; value iteration, policy iteration, Q-learning, SARSA, expected SARSA (`labs/gridworld.py`, `labs/tabular_rl.py`).
- [x] Experiment API with config, seed, series, metrics, logs, artifacts, comparison.
- [x] Visual endpoints: Q heatmap, trajectory, policy improvement, GD path, PPO clip curve.
- [ ] DQN/PPO/SAC neural implementations — **planned** (lessons with derivations/psuedocode exist).

### Phase 5 — RLHF laboratory
- [x] Bradley-Terry reward model fitted with NumPy gradient descent (`labs/preferences.py`).
- [x] Reward overoptimisation / hacking simulation with configurable proxy gap.
- [x] DPO reference loss and gradient on toy preference pairs (`labs/preferences.py`).
- [x] Lessons for SFT/LoRA, PPO/KL/GAE, DPO/IPO/KTO/ORPO/SimPO/GRPO/RLOO, reasoning with verifiable rewards.
- [ ] Transformer fine-tuning (TRL, PEFT, DeepSpeed) — **planned** until GPU worker exists.

### Phase 6 — Research laboratory
- [x] Curated paper DB with verified arXiv identifiers and structured notes.
- [x] Reproduction workspace API (status, notes, deviations, linked experiment, report).
- [x] Project marketplace API with milestone evidence.
- [ ] Automated PDF/equation extraction — **planned**.

### Phase 7 — Productionisation
- [x] Sandbox escape/DoS tests.
- [x] Experiment runner interface with `WORKER_MODE=local|celery` boundary.
- [x] Docker Compose with api/web/worker/postgres/redis services.
- [x] pytest suite + frontend typecheck/build gates.
- [ ] gVisor/Firecracker isolation — **planned** (required before public multi-tenant use).
- [ ] S3-compatible checkpoint storage — **planned**.

## Architecture decisions

1. **SQLite default, PostgreSQL optional.** Zero-setup local use matters more than distributed writes at this stage. ORM models are portable; only `db.py` changes.
2. **Synchronous bounded experiments.** All implemented labs finish in well under two seconds, so a request can run them directly through the runner abstraction. Heavy jobs go through the same task function dispatched to a worker; nothing expensive is claimed as working.
3. **Python sandbox is defence-in-depth, not a security boundary.** It stops accidental and naive malicious code, is suitable for a local/trusted cohort, and is explicitly documented. Production needs microVM isolation.
4. **Evidence-gated competency.** No lesson-completion shortcuts. Evidence kinds and gates are explicit and recomputed from a ledger.
5. **Verified research metadata only.** Papers are seeded from a hand-curated list of known arXiv IDs and cross-checked with the arXiv API where possible. No invented authors/venues/results.
6. **Inline deterministic datasets.** Small datasets ship as JSON so every experiment is reproducible offline with a checksum.

## Known limitations / outstanding tasks

- No LLM API keys wired in; judge/benchmark labs use deterministic local models. This is disclosed in the UI.
- No neural-network training; deep RL and transformer post-training are documented with equations but not executable here yet.
- Single-user-per-token auth is functional but has no email verification, password reset, RBAC UI, or rate limiting.
- Celery worker service exists in Compose but the local executor is the tested path.
- Paper notes are curated summaries, not full reproductions; `repro_status` starts `not_started` for all.
- Frontend charts use Recharts; Monaco loads from CDN in the browser, so the coding lab needs network access on first load. A local Monaco bundle is a follow-up.

## Next implementation steps

1. Visual browser review of the full workflow (HTTP-level smoke test already passes): register -> lesson -> tests -> experiment -> evidence -> portfolio.
2. Add rate limiting and per-user submission quotas.
3. Wire a real LLM provider for LLM-as-a-Judge and rubric grading behind a user-supplied key.
4. Implement a minimal PyTorch DQN in the worker image (CPU, small grid) and expose it as an experiment.
5. Add teacher notes / answer walkthroughs revealed only after passing tests.
6. Add PDF export of portfolio reports.

## Commands

```bash
# Backend
cd backend && python3 -m uvicorn app.main:app --reload --port 8000
cd backend && python3 -m pytest -q

# Frontend
cd frontend && npm run dev
cd frontend && npm run build

# All-in-one (requires Docker)
docker compose up --build

# Full gate (backend tests + frontend typecheck/build)
bash scripts/test.sh
```

Port note: the local machine already had a service on port 8000, so the live smoke test used `--port 8010` with `NEXT_PUBLIC_API_URL=http://127.0.0.1:8010`. The documented default remains 8000; set `NEXT_PUBLIC_API_URL` before `npm run dev` if you change the API port. The project is initialised as its own git repository so each phase can be committed independently.
