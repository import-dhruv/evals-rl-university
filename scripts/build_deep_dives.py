"""Register the long-form deep-dive lessons with the additive curriculum seeder."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "backend" / "app" / "content" / "lessons"
OUT = ROOT / "backend" / "app" / "content" / "deep_dives.json"

# slug, title, track, module, module title, visual, minutes
DIVES = [
    ("deep-eval-statistics", "Deep dive: statistical theory of evaluation", "evaluation-engineering", "deep-dives-evals",
     "Module 6 — Evaluation Engineering Deep Dives", "confidence_intervals", 60),
    ("deep-judge-calibration", "Deep dive: LLM judge calibration and bias", "evaluation-engineering", "deep-dives-evals",
     "", "judge_bias", 60),
    ("deep-benchmark-validity", "Deep dive: benchmark validity and reliability", "evaluation-engineering", "deep-dives-evals",
     "", "per_case_table", 55),
    ("deep-agent-reliability", "Deep dive: agent reliability and trajectory analysis", "evaluation-engineering", "deep-dives-evals",
     "", "trajectory", 60),
    ("deep-contamination", "Deep dive: contamination detection engineering", "evaluation-engineering", "deep-dives-evals",
     "", "per_case_table", 50),
    ("deep-eval-infrastructure", "Deep dive: production evaluation infrastructure", "evaluation-engineering", "deep-dives-evals",
     "", "dashboard", 55),
    ("deep-bellman-contraction", "Deep dive: Bellman operators and convergence proofs", "reinforcement-learning", "deep-dives-rl",
     "Module 6 — Reinforcement Learning Deep Dives", "q_heatmap", 65),
    ("deep-mc-vs-td", "Deep dive: Monte Carlo vs temporal difference", "reinforcement-learning", "deep-dives-rl",
     "", "gd_path", 60),
    ("deep-qlearning-bias", "Deep dive: Q-learning convergence and overestimation", "reinforcement-learning", "deep-dives-rl",
     "", "q_heatmap", 60),
    ("deep-policy-gradient", "Deep dive: the policy gradient theorem", "reinforcement-learning", "deep-dives-rl",
     "", "gd_path", 70),
    ("deep-gae-actor-critic", "Deep dive: actor-critic and generalized advantage estimation", "reinforcement-learning", "deep-dives-rl",
     "", "gd_path", 65),
    ("deep-ppo-clipping", "Deep dive: PPO clipping, KL and implementation", "reinforcement-learning", "deep-dives-rl",
     "", "ppo_clip", 70),
    ("deep-rlhf-objective", "Deep dive: deriving the RLHF objective", "rlhf-post-training", "deep-dives-rlhf",
     "Module 6 — RLHF Deep Dives", "rlhf_flow", 70),
    ("deep-bradley-terry", "Deep dive: Bradley-Terry reward modelling", "rlhf-post-training", "deep-dives-rlhf",
     "", "preference_curve", 65),
    ("deep-dpo-derivation", "Deep dive: DPO from first principles", "rlhf-post-training", "deep-dives-rlhf",
     "", "dpo_shift", 75),
    ("deep-dpo-family", "Deep dive: the DPO algorithm family", "rlhf-post-training", "deep-dives-rlhf",
     "", "dpo_shift", 65),
    ("deep-grpo-reasoning", "Deep dive: GRPO and reasoning with verifiable rewards", "rlhf-post-training", "deep-dives-rlhf",
     "", "reward_hacking", 70),
    ("deep-reward-hacking", "Deep dive: reward hacking and overoptimisation", "rlhf-post-training", "deep-dives-rlhf",
     "", "reward_hacking", 65),
]


def main() -> None:
    modules: dict[str, dict] = {}
    for slug, title, track, module, module_title, visual, minutes in DIVES:
        path = LESSONS / f"{slug}.md"
        if not path.exists():
            raise SystemExit(f"missing deep dive markdown: {path}")
        entry = modules.setdefault((track, module), {
            "track": track, "slug": module, "title": module_title,
            "description": "Long-form derivations, worked examples and engineering walkthroughs for advanced practitioners.",
            "lessons": [],
        })
        entry["lessons"].append({
            "slug": slug, "title": title, "markdown_file": f"{slug}.md",
            "visual_type": visual, "estimated_minutes": minutes,
        })
    OUT.write_text(json.dumps(list(modules.values()), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"registered {len(DIVES)} deep dives in {len(modules)} modules")


if __name__ == "__main__":
    main()
