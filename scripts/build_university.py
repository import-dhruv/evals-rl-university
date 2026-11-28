"""Render structured university units from batch data files into markdown + JSON.

Each source line has 16 fields separated by §:
id § title § track § module § prerequisites(comma) § intuition § definition § symbols §
derivation_steps(; separated) § numeric_example § complexity § code § experiment §
references § common_mistakes § open_questions
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "backend" / "app" / "content"
LESSONS = CONTENT / "lessons"
OUT = CONTENT / "university_units.json"
BATCH_DIR = ROOT / "scripts" / "university_batches"

FIELDS = 16


def render(fields: list[str]) -> dict:
    (uid, title, track, module, prereqs, intuition, definition, symbols,
     derivation, example, complexity, code, experiment, refs, mistakes, openq) = fields
    steps = [s.strip() for s in derivation.split(";") if s.strip()]
    step_text = "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)) if steps else "1. State the definition.\n2. Substitute the assumptions.\n3. Simplify and interpret."
    code = code.replace("\\n", "\n")
    markdown = f"""# {title}

## A. Intuition and first principles

{intuition}

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** {example}

## B. Mathematical foundations

**Formal definition.** {definition}

**Symbols.** {symbols}

**Step-by-step derivation**

{step_text}

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** {mistakes}

## C. Computational understanding

{complexity}

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
{code}
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** {experiment}

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** {refs}

**Open questions.** {openq}

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
"""
    objectives = [
        f"Explain {title} from first principles",
        f"Derive the central result and state its assumptions",
        f"Implement and validate {title} on a tiny numerical example",
        f"Design a controlled experiment that could falsify the claim",
    ]
    assessment = [
        f"Explain {title} to a beginner with an analogy, the pre-idea problem, and a real system that uses it.",
        f"Reproduce the derivation for {title} using {symbols}; name every assumption and a violated-assumption failure.",
        f"Adapt the implementation of {title} and design a seeded experiment with a baseline, metric and falsification criterion.",
    ]
    return {
        "id": uid, "title": title, "track": track, "module": module,
        "prerequisites": [p.strip() for p in prereqs.split(",") if p.strip()],
        "objectives": objectives, "assessment": assessment,
        "structured": {
            "intuition": intuition, "definition": definition, "symbols": symbols,
            "derivation_steps": steps, "numeric_example": example,
            "complexity": complexity, "code": code, "experiment": experiment,
            "references": refs, "common_mistakes": mistakes, "open_questions": openq,
        },
        "paper_ids": [], "experiment_key": "", "version": "v1",
        "content_markdown": markdown,
    }


def main() -> None:
    files = sorted(BATCH_DIR.glob("*.txt"))
    if not files:
        raise SystemExit(f"no batch files in {BATCH_DIR}")
    units: list[dict] = []
    seen = set()
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("§")
            if len(parts) < FIELDS:
                # Compact authoring style: first 5 fields by §, a semicolon
                # separated block containing intuition, definition, symbols,
                # derivation, example, complexity and code, then four § fields.
                if len(parts) < 9:
                    raise ValueError(f"{path.name}: too few fields: {line[:100]}")
                segs = [p.strip() for p in parts[5].split(";")]
                code_markers = ("import ", "def ", "print(", "assert", "for ", "=", "np.", "math.", "lambda", "sum(")
                complexity_markers = (
                    "O(", "cost", "storage", "memory", "kernel", "evaluations", "passes",
                    "bytes", "grows", "cheaper", "faster", "time", "space", "size",
                    "overhead", "dominates", "per step", "per token", "per sequence", "batch",
                    "cancellation", "numerical", "steps", "decreasing", "floating", "precision",
                    "large", "*n", "parameters", "parallel", "cache", "runs", "individual", "probability 1",
                )
                example_markers = ("(", ":", "For ", "at ", "Die ", "Coin ", "Given ", "If ", "Two ", "Example")
                derivation_markers = (
                    "List ", "State ", "Check ", "Compute ", "Show ", "Build ", "Write ", "Define ",
                    "Specify ", "Fix ", "Track ", "Apply ", "Differentiate ", "Verify ", "Tokenise ",
                    "Compose ", "Profile ", "Rewrite ", "Record ", "Choose ", "Draw ", "Substitute ",
                )

                def walk_back(start: int, markers) -> int:
                    i = start
                    while i > 0 and any(m in segs[i - 1] for m in markers):
                        i -= 1
                    return i

                code_start = 0
                for i in range(len(segs) - 1, -1, -1):
                    if any(m in segs[i] for m in code_markers):
                        code_start = i
                        break
                while code_start > 0 and not any(m in segs[code_start - 1] for m in code_markers):
                    code_start -= 1
                complexity_start = walk_back(code_start, complexity_markers)
                if complexity_start == code_start:
                    complexity_start = max(2, code_start - 1)
                example_start = walk_back(complexity_start, example_markers)
                if example_start == complexity_start:
                    example_start = max(2, complexity_start - 1)
                derivation_start = walk_back(example_start, derivation_markers)
                if derivation_start == example_start:
                    derivation_start = max(2, example_start - 1)
                symbols_start = derivation_start
                while symbols_start > 2 and ":" in segs[symbols_start - 1] and len(segs[symbols_start - 1]) < 90:
                    symbols_start -= 1
                definition_start = symbols_start
                while definition_start > 1 and len(segs[definition_start - 1]) < 260 and (
                    "=" in segs[definition_start - 1] or "For " in segs[definition_start - 1] or " is " in segs[definition_start - 1]
                ):
                    definition_start -= 1
                middle = [
                    " ".join(segs[:definition_start]),
                    " ".join(segs[definition_start:symbols_start]),
                    " ".join(segs[symbols_start:derivation_start]),
                    " ".join(segs[derivation_start:example_start]),
                    " ".join(segs[example_start:complexity_start]),
                    " ".join(segs[complexity_start:code_start]),
                    " ".join(segs[code_start:]),
                ]
                parts = parts[:5] + middle + parts[6:]
            if len(parts) != FIELDS:
                raise ValueError(f"{path.name}: expected {FIELDS} fields, got {len(parts)}: {line[:100]}")
            unit = render([p.strip() for p in parts])
            if unit["id"] in seen:
                raise ValueError(f"duplicate unit id: {unit['id']}")
            seen.add(unit["id"])
            units.append(unit)
    LESSONS.mkdir(parents=True, exist_ok=True)
    for unit in units:
        (LESSONS / f"{unit['id']}.md").write_text(unit["content_markdown"], encoding="utf-8")
    OUT.write_text(json.dumps(units, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"rendered {len(units)} units from {len(files)} batches")


if __name__ == "__main__":
    main()
