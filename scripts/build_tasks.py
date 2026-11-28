"""Generate the RL engineer / RL researcher task backlog."""
from __future__ import annotations

import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "backend" / "app" / "content" / "tasks.json"

# title § category § role § level § description § deliverable
ROWS = r"""
Implement a deterministic Gridworld environment§Environment Engineering§engineer§beginner§Build reset/step with typed spaces, seeded transitions and absorbing terminal states. Verify transition rows sum to one.§Passing environment test suite
Implement transition and reward models from first principles§Environment Engineering§engineer§beginner§Derive P(s'|s,a) and R(s,a,s') for a small MDP and compare simulated frequencies against the model.§Model verification notebook
Set up seeded experiment tracking§Experimentation§engineer§beginner§Record config, seed, code commit, dataset hash and model version for every run. Never log aggregates without a manifest.§Reproducible run manifest
Implement accuracy, precision, recall and F1 from scratch§Evaluation Engineering§engineer§beginner§Compute metrics without a library, including zero-division handling and confusion matrix orientation.§Metric module with unit tests
Implement bootstrap confidence intervals§Evaluation Engineering§engineer§beginner§Resample per-case scores with a recorded seed and report intervals for means and paired differences.§Bootstrap utility with tests
Implement epsilon-greedy, UCB and Thompson sampling§Algorithm Implementation§engineer§beginner§Run all three on identical bandit means and seeds; compare regret and optimal-action rate.§Multi-seed comparison chart
Implement one-step Bellman expectation sweep§Algorithm Implementation§engineer§beginner§Apply the policy expectation operator with uniform policy and verify against a hand-computed value.§Tested Bellman function
Implement value iteration and policy iteration§Algorithm Implementation§engineer§beginner§Solve the same gridworld with both methods and compare iteration counts and final policies.§Convergence report
Implement Q-learning and SARSA control§Algorithm Implementation§engineer§beginner§Train both on identical seeds and explain the on-policy versus off-policy difference from the curves.§Learning curve artifact
Implement expected SARSA§Algorithm Implementation§engineer§beginner§Replace the sampled next action with the policy expectation and compare variance against SARSA.§Variance comparison
Implement n-step returns and eligibility traces§Algorithm Implementation§engineer§intermediate§Interpolate between TD(0) and Monte Carlo; verify lambda extremes reduce to known methods.§TD(lambda) implementation
Implement first-visit and every-visit Monte Carlo prediction§Algorithm Implementation§engineer§intermediate§Estimate values from complete episodes and compare bias and variance to TD.§MC vs TD report
Implement a replay buffer with content hashing§Infrastructure§engineer§intermediate§Store transitions with deterministic keys, support uniform and prioritized sampling, and verify replay determinism.§Replay buffer module
Implement a target network with soft updates§Algorithm Implementation§engineer§intermediate§Add tau-based target updates to DQN and measure Q-value magnitude before and after.§Stabilised DQN run
Implement Double DQN and quantify overestimation bias§Algorithm Implementation§engineer§intermediate§Decouple selection and evaluation; plot average Q against episode return.§Bias analysis
Implement Dueling DQN architecture§Algorithm Implementation§engineer§intermediate§Split V and A streams with mean subtraction; inspect learned value maps.§Architecture module
Implement prioritized experience replay with importance weights§Algorithm Implementation§engineer§intermediate§Use a sum-tree, anneal beta and verify that removing weights biases the loss.§PER implementation
Implement a minimal neural network from scratch§Algorithm Implementation§engineer§intermediate§Build a 2-layer network with backpropagation and verify gradients numerically.§Gradient-check notebook
Implement REINFORCE with a baseline§Algorithm Implementation§engineer§intermediate§Use a value baseline, normalise returns and compare variance against vanilla REINFORCE.§Policy gradient run
Implement an actor-critic agent§Algorithm Implementation§engineer§intermediate§Maintain separate policy and value networks; log advantage statistics and value explained variance.§Actor-critic agent
Implement Generalized Advantage Estimation§Algorithm Implementation§engineer§intermediate§Compute GAE backwards with terminal handling and verify lambda=0 and lambda=1 limits.§GAE module with tests
Implement PPO from scratch with clipping and diagnostics§Algorithm Implementation§engineer§advanced§Store old log-probs, clip ratios, log KL, clip fraction and entropy per update.§PPO agent and diagnostic dashboard
Implement TRPO with conjugate gradients§Algorithm Implementation§engineer§advanced§Solve the KL-constrained step with a trust region and line search; compare against PPO.§TRPO reference implementation
Implement DDPG for continuous control§Algorithm Implementation§engineer§advanced§Add target networks, replay and exploration noise; tune noise scale.§DDPG run on MuJoCo-style task
Implement TD3 with delayed updates and target smoothing§Algorithm Implementation§engineer§advanced§Use twin critics, delayed actor updates and clipped noise; compare Q bias with DDPG.§TD3 implementation
Implement SAC with automatic temperature tuning§Algorithm Implementation§engineer§advanced§Maximise entropy-augmented reward and auto-tune alpha to a target entropy.§SAC implementation
Implement a distributional RL agent (C51)§Algorithm Implementation§engineer§advanced§Project the return distribution onto a fixed support and verify mean consistency with a value-based agent.§C51 implementation
Implement a behaviour cloning baseline§Post-training Engineering§engineer§intermediate§Train on expert demonstrations and measure performance versus demonstration count.§BC baseline report
Implement a reward model with Bradley-Terry loss§Post-training Engineering§engineer§intermediate§Fit on preference pairs, report held-out accuracy, calibration and length correlation.§Reward model artifact
Implement DPO from scratch§Post-training Engineering§engineer§intermediate§Compute the implicit reward margin from policy and reference log-probs; verify the analytic gradient.§DPO implementation
Implement IPO, KTO, ORPO and SimPO variants§Post-training Engineering§engineer§advanced§Compare objectives on one frozen preference dataset with matched compute.§Variant comparison table
Implement a GRPO training loop§Post-training Engineering§engineer§advanced§Sample groups, compute normalised advantages, clip ratios and monitor group reward variance.§GRPO trainer
Implement a verifier for math and code rewards§Post-training Engineering§engineer§advanced§Build symbolic/checker-based rewards and unit-test them with wrong answers.§Verifier test suite
Build an evaluation harness for tool-use accuracy§Agent Evaluation§engineer§intermediate§Log tool calls, validate arguments, and score selection accuracy separately from task success.§Agent harness
Build a trajectory replay and failure-clustering tool§Agent Evaluation§engineer§advanced§Store seeded trajectories, cluster first divergences and report failure-mode distribution.§Failure clustering report
Run an agent for 1000 executions and report reliability§Agent Evaluation§engineer§advanced§Compute success rate with Wilson intervals and cost-weighted success.§Reliability report
Implement a benchmark scoring pipeline with per-case records§Evaluation Engineering§engineer§intermediate§Version the scorer, normalise responses and emit per-case scores with checksums.§Scorer module
Implement n-gram contamination detection§Evaluation Engineering§engineer§intermediate§Flag high-overlap items, review manually and publish an audit.§Contamination report
Build a regression gate with paired statistical tests§Evaluation Engineering§engineer§advanced§Block merges on significant cohort degradation with multiple-comparison correction.§CI gate configuration
Implement a distributed evaluation queue§Infrastructure§engineer§advanced§Use idempotent per-case tasks, worker pool and partial result persistence.§Worker service
Implement cache keys that include prompt and model versions§Infrastructure§engineer§intermediate§Hash every output-affecting input; verify invalidation on prompt change.§Cache module with invalidation tests
Add structured logging and replay endpoints to the eval system§Infrastructure§engineer§advanced§Log run_id, case_id and versions; implement single-case replay.§Observability dashboard
Add Docker Compose for API, worker, database and queue§Infrastructure§engineer§intermediate§Separate web, execution and training processes with pinned images.§Working Compose stack
Add sandbox resource limits and escape tests for learner code§Infrastructure§engineer§advanced§Validate AST, restrict builtins, set rlimits and test containment.§Security test report
Run a multi-seed comparison of three RL algorithms§Experimentation§engineer§intermediate§Use identical environments and seeds; report mean curves with confidence bands.§Comparison figure
Run a hyperparameter sweep with logged configurations§Experimentation§engineer§intermediate§Sweep learning rate and discount factor; report sensitivity.§Sweep artifact
Run an ablation study on a trained agent§Experimentation§engineer§advanced§Remove one component at a time and quantify its contribution.§Ablation table
Profile training throughput and memory usage§Experimentation§engineer§intermediate§Measure steps per second, peak memory and GPU utilisation.§Profile report
Write a reproducibility checklist for every experiment§Experimentation§engineer§beginner§Record seed, versions, checksums and exact commands.§Checklist template
Debug a divergent Q-learning run by inspecting reward scale and alpha§Debugging§engineer§intermediate§Reduce alpha, normalise rewards and verify convergence.§Debugging note
Debug a PPO collapse by inspecting KL and clip fraction§Debugging§engineer§advanced§Identify the update that broke the policy and fix the step size or epochs.§Incident analysis
Debug a reward-model exploit found by an agent§Debugging§engineer§advanced§Trace the exploit to an overoptimised proxy and add adversarial data.§Exploit analysis
Verify all results are reproducible from stored manifests§Debugging§engineer§intermediate§Re-run five past experiments and compare metrics byte-for-byte.§Reproducibility verification
Implement a model registry with immutable weight hashes§Infrastructure§engineer§advanced§Pin model and tokenizer revisions; prevent 'latest' aliases in reports.§Registry service
Implement prompt and dataset versioning with checksums§Infrastructure§engineer§intermediate§Hash artifacts and make every score reference exact versions.§Versioning module
Add CI/CD jobs that run fast and nightly eval suites§Infrastructure§engineer§advanced§Gate on paired tests and post structured reports.§CI pipeline
Implement online quality monitoring with drift metrics§Infrastructure§engineer§advanced§Track PSI, proxy quality and judge disagreement on sampled traffic.§Monitoring dashboard
Read and summarise a foundational RL paper§Research Practice§researcher§beginner§Extract the problem, equations, algorithm and experimental setup in structured notes.§Paper note
Verify every citation and URL in a literature review§Research Practice§researcher§beginner§Cross-check titles, authors and dates against arXiv or publisher pages.§Verified bibliography
Reproduce a tabular RL algorithm from a paper§Reproducibility§researcher§beginner§Reimplement the algorithm exactly and compare learning curves.§Reproduction notebook
Reproduce PPO and document deviations§Reproducibility§researcher§intermediate§Match hyperparameters and report every deviation with quantitative impact.§Reproduction report
Reproduce DPO and compare against the reported result§Reproducibility§researcher§intermediate§Use identical preference data and evaluation judge.§Reproduction report
Reproduce GRPO on a small reasoning dataset§Reproducibility§researcher§advanced§Report group reward variance, KL and pass@k curves.§Reproduction report
Extract and re-derive every equation in a chosen paper§Research Practice§researcher§intermediate§Check derivations step by step and flag errors or missing assumptions.§Derivation notes
Design a pre-registered experiment with hypothesis and power analysis§Experimental Design§researcher§intermediate§State the primary metric, effect size and sample size before running.§Pre-registration document
Run a paired statistical comparison of two methods§Experimental Design§researcher§intermediate§Use McNemar and bootstrap intervals on identical cases.§Statistical analysis
Correct for multiple comparisons across a leaderboard§Experimental Design§researcher§advanced§Apply Bonferroni or Benjamini-Hochberg and group statistical ties.§Corrected leaderboard
Design an ablation study with controlled variables§Experimental Design§researcher§intermediate§Change one component at a time with matched seeds and compute.§Ablation plan
Audit a benchmark for construct and content validity§Evaluation Research§researcher§advanced§Write the construct definition and check coverage and split-half reliability.§Validity audit
Develop a new evaluation metric for agent trajectories§Novel Research§researcher§advanced§Propose a process metric and validate it against human judgments.§Metric paper draft
Develop a novel exploration strategy§Novel Research§researcher§advanced§Design an intrinsic reward, prove or analyse its bias, and test on hard-exploration tasks.§Method prototype
Develop a novel reward-shaping scheme with policy invariance§Novel Research§researcher§advanced§Use potential-based shaping and verify the optimal policy is unchanged.§Method prototype
Design a new benchmark for long-horizon agents§Novel Research§researcher§advanced§Define the construct, validate tasks, run baselines and publish a dataset card.§Benchmark release
Investigate reward hacking in a small language model§Alignment Research§researcher§advanced§Measure proxy-gold gap across KL budgets and identify early warning signals.§Empirical study
Compare judge models for evaluation reliability§Alignment Research§researcher§advanced§Measure kappa, ECE, position and verbosity bias across judges.§Comparative study
Study reward-model generalisation out of distribution§Alignment Research§researcher§advanced§Train on one policy and evaluate rewards on another; quantify the gap.§Study report
Investigate outcome versus process supervision for reasoning§Reasoning Research§researcher§advanced§Compare sample efficiency and pass@k under matched compute.§Study report
Study test-time compute scaling with verifiers§Reasoning Research§researcher§advanced§Plot accuracy against inference tokens for sampling and search.§Scaling study
Design a verifier that resists adversarial wrong answers§Reasoning Research§researcher§advanced§Red-team the verifier and measure false accept rate.§Verifier evaluation
Investigate reward model saturation and overoptimisation§Alignment Research§researcher§advanced§Fit an overoptimisation curve and locate the gold-reward peak.§Analysis report
Study inter-annotator agreement for preference data§Alignment Research§researcher§intermediate§Compute kappa and alpha, revise guidelines and re-measure.§Annotation study
Develop an original preference optimisation objective§Novel Research§researcher§research-grade§Derive the objective, prove its properties and compare against DPO.§Method paper draft
Develop an original RL algorithm and analyse convergence§Novel Research§researcher§research-grade§Provide a theoretical result and empirical validation on standard environments.§Research paper
Write a reproducible experiment report with all artifacts§Publication§researcher§intermediate§Include manifest, checksums, seeds, code and rendered figures.§Report
Release code, checkpoints and dataset with licenses§Publication§researcher§advanced§Publish immutable artifacts and a README with exact reproduction commands.§Public repository
Submit a paper to a workshop or conference§Publication§researcher§research-grade§Write related work, experiments and limitations; respond to reviews.§Submitted manuscript
Peer-review a paper in the field§Publication§researcher§intermediate§Provide a structured review with reproducibility checks.§Review report
Replicate another researcher's published result independently§Reproducibility§researcher§advanced§Run from their artifacts without contacting the authors and document deviations.§Replication note
Maintain a research logbook of all experiments and failures§Research Practice§researcher§beginner§Record every hypothesis, run and negative result with timestamps.§Logbook
Run a literature sweep on a new subfield each month§Research Practice§researcher§beginner§Summarise ten papers and maintain a verified bibliography.§Literature notes
Identify an open problem from limitations sections§Research Practice§researcher§intermediate§Select a problem with feasible compute and a measurable baseline.§Problem statement
Write a failure-mode taxonomy for RL agents§Evaluation Research§researcher§intermediate§Cluster observed failures into a shared vocabulary with examples.§Taxonomy document
Design a human study for agent evaluation§Evaluation Research§researcher§advanced§Pre-register protocol, sample size and analysis plan.§Study protocol
Measure statistical power of a planned research study§Experimental Design§researcher§intermediate§Compute required sample size from pilot variance and target effect.§Power analysis
Build a reproduction package for a chosen paper§Reproducibility§researcher§advanced§Include code, data, configs, seeds and a deviation log.§Reproduction package
Run a scaling experiment over model size or compute§Novel Research§researcher§research-grade§Report compute-matched results with confidence intervals.§Scaling report
Study safety properties of a trained RL agent§Alignment Research§researcher§advanced§Evaluate constraint violations, worst-case states and distribution shift.§Safety evaluation
Develop a mechanistic evaluation of reward circuits§Alignment Research§researcher§research-grade§Probe internal representations linked to reward hacking behaviour.§Analysis report
Write a dataset card with provenance and licensing§Publication§researcher§beginner§Document sources, transformations, checksums and intended use.§Dataset card
Create a leaderboard with uncertainty and versioning§Evaluation Research§researcher§intermediate§Show confidence intervals, statistical ties and evaluation dates.§Leaderboard
Audit an evaluation suite for leakage across splits§Evaluation Research§researcher§intermediate§Check near-duplicates and canary tokens before publishing.§Leakage audit
Publish a negative result with full reproducibility artifacts§Publication§researcher§advanced§Document the hypothesis, method and why the result failed.§Negative result report
Design a research roadmap for the next quarter§Research Practice§researcher§intermediate§Prioritise problems by impact, feasibility and compute cost.§Roadmap document
Mentor a junior engineer through an RL implementation§Research Practice§researcher§intermediate§Review their code, experiments and written explanations.§Mentorship notes
Present research findings at a reading group or seminar§Publication§researcher§beginner§Prepare a clear talk with reproducible figures.§Slides
"""


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:80]


def main() -> None:
    tasks = []
    seen = set()
    for row in ROWS.strip().splitlines():
        parts = row.split("§")
        if len(parts) != 6:
            raise ValueError(f"malformed task row: {row[:90]}")
        title, category, role, level, description, deliverable = [p.strip() for p in parts]
        sid = slugify(title)
        if sid in seen:
            raise ValueError(f"duplicate task slug: {sid}")
        seen.add(sid)
        tasks.append({
            "id": sid, "title": title, "category": category, "role": role,
            "level": level, "description": description, "deliverable": deliverable,
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {len(tasks)} tasks to {OUT}")


if __name__ == "__main__":
    main()
