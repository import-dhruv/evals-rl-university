# Persistent implementation manifest

This manifest is the resumable checkpoint for the master transformation. Each batch writes content files plus a registration JSON, seeds additively, and is never overwritten once complete.

## Phase 1 — Audit: COMPLETE

See `docs/AUDIT.md`. Measured median lesson length was 180 words, 19/207 lessons had graded exercises, and no structured derivation/assessment fields existed.

## Phase 2 — Architecture: COMPLETE

- Added `UniversityUnit`, `UniversityEdge`, `UnitMastery` models.
- Added `/api/university/tree`, `/search`, `/graph`, `/units/{id}`, `/units/{id}/assessment`, `/progress`.
- Added shadcn pages `/university`, `/university/[id]`, `/knowledge-graph` and navigation entries.
- Each unit stores intuition, formal definition, symbols, derivation steps, numeric example, complexity, code, experiment design, references, common mistakes, open questions, objectives and a 3-part mastery assessment.
- Renderer: `scripts/build_university.py`; batch files: `scripts/university_batches/*.txt`.

## Phase 3 — Content batches

| Batch | Scope | Units | Status |
|---|---|---:|---|
| 01 | T0 Mathematics for AI Research, Programming for Research Engineering, ML Foundations | 48 | **COMPLETE** |
| 02 | Track A modules 1–4: evaluation science, statistics, traditional ML evaluation, LLM metrics | 40 | **COMPLETE** |
| 03 | Track A modules 5–8: judges, agents, infrastructure, advanced eval research | 33 | **COMPLETE** |
| 04 | Track B modules 1–6: intro, bandits, MDPs, DP, Monte Carlo, TD | 24 | **COMPLETE** |
| 05 | Track B modules 7–10: function approximation, deep RL, policy optimisation, model-based | 50 | PENDING |
| 06 | Track B modules 11–14: offline RL, exploration, advanced RL, theory | 50 | PENDING |
| 07 | Track C modules 1–4: LM foundations, SFT, preference learning, RLHF | 50 | PENDING |
| 08 | Track C modules 5–7: DPO family, reasoning, modern post-training | 45 | PENDING |
| 09 | Track D research engineering and research methodology | 40 | PENDING |
| 10 | Paper library expansion into 16 research categories with structured analysis | 40 papers | PENDING |
| 11 | Coding lab: hidden tests and reference solutions for every major algorithm | 40 exercises | PENDING |
| 12 | Experiment lab: 24 hypothesis-driven experiments with IV/DV/baselines | 24 experiments | PENDING |
| 13 | Content validator: links, derivations, code execution, completeness score | — | PENDING |

**Completed units: 145. Remaining batches must be continued in order from batch 05.**

## Additional features completed in this phase

- Research workspace: personal notes and research-idea database with hypothesis/gap/experiments/contribution fields and status transitions.
- Curriculum coverage audit API and page: per-unit quality score from code, experiment, references, derivation, prerequisites and assessment.
- Domain taxonomy API and page for the 12 requested research domains.
- Task states expanded to the eight learning states plus in_progress/done/blocked; daily/weekly/monthly plan generated from configurable hours/day.

## Rule for continuation

Do not edit completed batch files or files under `backend/app/content/lessons/` whose names begin with `u-`. Add a new `scripts/university_batches/NN_*.txt`, run `python3 scripts/build_university.py`, then reseed. The seeder skips existing unit IDs, so learner evidence is preserved.

## Quality standard

Every unit must include all seven sections (A–G), a worked numerical example, runnable code, an experiment design with seeds and a baseline, real references, common mistakes and a three-part mastery assessment. No unit is complete if its code fails or its references are fabricated.
