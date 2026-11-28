# Full platform audit — 2026-11-28

## Inventory (measured from the live database)

| Artifact | Count |
|---|---|
| Tracks | 4 (First Principles, Evals, RL, RLHF) |
| Modules | 19 |
| Lessons | 207 |
| Graded coding exercises | 19 |
| Task-board tasks | 10,000 |
| Verified papers | 23 |
| Projects | 30 |
| Median lesson length | **180 words** |
| Shortest lessons | 148–160 words (`simpo`, `ddpg`, `model-free-rl`, `benchmark-validity`, `a2c`, …) |

## Findings

1. **The theory is genuinely too shallow.** A 180-word median cannot contain a derivation, a numerical example, an implementation, an experiment design and a research perspective. The First Principles and deep-dive tiers are better, but they cover only 34 of 207 lessons.
2. **Only 19 of 207 lessons have hidden-test exercises.** Most topics are unexecutable.
3. **No structured content fields.** Lessons are a single markdown blob; there is no `intuition`, `derivation`, `assessment`, `prerequisites` or `mastery_criteria` field to validate.
4. **No knowledge graph.** Prerequisites are empty lists; concept→paper and concept→experiment links do not exist.
5. **Coverage gaps versus the master curriculum:** Track 0 (logic, set theory, sequences, limits, Jacobians, Hessians, Taylor series, matrix calculus, constrained optimisation, convexity, SVD, CLT, concentration inequalities, Fisher information, CUDA, distributed computing), most of Track A modules 2–8, RL modules 7–14, Track C module 7, Track D and the research-methodology course are missing or only partially present.
6. **Papers:** 23 verified records exist, but they are not categorised into the 16 requested research areas, and most lack the required structured fields (hypothesis, baselines, ablations, critical analysis, reproduction steps).
7. **Experiments:** 14 runnable algorithms exist, far short of the 24 required lab experiments; no hypothesis/IV/DV metadata is exposed.
8. **Quality gates:** no automated content validator, no link checker, no per-unit completeness score.

## What is sound and must be preserved

- Architecture: FastAPI + SQLAlchemy + Next.js + shadcn UI + sandboxed execution.
- Auth, evidence ledger, competency gates, portfolio, task board, 10k tasks.
- Navigation: First Principles, Evals, RL, RLHF, Papers, Experiments, Lab, Projects, Benchmarks, Progress, Portfolio, Task Board.
- All 207 lessons, 19 exercises, 23 papers, 30 projects and all APIs.

## Remediation plan

See `IMPLEMENTATION_MANIFEST.md`. Work proceeds in persistent batches; each batch writes content files and a registration JSON, then a seeder adds units additively. Completed batches are never overwritten.
