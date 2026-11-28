"""Register first-principles chapters: deep, story-driven theory from zero."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "backend" / "app" / "content" / "lessons"
OUT = ROOT / "backend" / "app" / "content" / "first_principles.json"

CHAPTERS = [
    ("fp-counting-probability", "1. A bag of marbles: counting, chance and probability", "none", 35),
    ("fp-averages-variance", "2. Averages, surprises and why one try is not enough", "monte_carlo", 40),
    ("fp-functions-models", "3. Functions and models: machines that turn inputs into answers", "none", 35),
    ("fp-gradients", "4. Gradients: finding downhill in a foggy landscape", "gd_path", 45),
    ("fp-decisions-uncertainty", "5. Choosing when you are not sure: bandits and exploration", "bandit_curves", 45),
    ("fp-states-markov", "6. States and memory: the Markov idea", "none", 40),
    ("fp-rewards-goals", "7. Rewards and goals: what does 'better' mean?", "reward_hacking", 40),
    ("fp-bellman", "8. The Bellman equation: today's choice and tomorrow's value", "q_heatmap", 50),
    ("fp-learning-returns", "9. Learning from experience: Monte Carlo and TD", "gd_path", 45),
    ("fp-q-sarsa", "10. Q-learning and SARSA: two ways to learn from mistakes", "trajectory", 45),
    ("fp-neural-networks", "11. Neural networks: tiny switches that learn", "none", 50),
    ("fp-policy-gradients", "12. Policy gradients: learning by praise and blame", "gd_path", 50),
    ("fp-kl-ppo", "13. Staying close to a good teacher: KL and PPO", "ppo_clip", 50),
    ("fp-preferences-rlhf", "14. Learning from preferences: reward models, DPO and GRPO", "dpo_shift", 55),
    ("fp-evaluation", "15. How do we know it works? Evaluation from first principles", "confidence_intervals", 45),
    ("fp-agents-long-tasks", "16. Agents, tools and long tasks: reliability from first principles", "trajectory", 50),
]


def main() -> None:
    for slug, *_ in CHAPTERS:
        path = LESSONS / f"{slug}.md"
        if not path.exists():
            raise SystemExit(f"missing chapter: {path}")
    OUT.write_text(json.dumps([
        {
            "track": "first-principles", "slug": "from-zero",
            "title": "Track 0 — First Principles",
            "description": "Start here if you want to truly understand. Every idea is built from everyday examples, with no assumed mathematics.",
            "lessons": [
                {
                    "slug": slug, "title": title, "markdown_file": f"{slug}.md",
                    "visual_type": visual, "estimated_minutes": minutes,
                }
                for slug, title, visual, minutes in CHAPTERS
            ],
        }
    ], indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"registered {len(CHAPTERS)} first-principles chapters")


if __name__ == "__main__":
    main()
