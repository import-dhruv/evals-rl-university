"""Build backend/app/content/papers.json from verified arXiv metadata.

Metadata (title, authors, dates, abstract, PDF URL) comes from the official
arXiv Atom API. The `notes` below are original editorial summaries written for
this platform; they are deliberately qualitative and contain no invented numbers.
"""
from __future__ import annotations

import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "backend" / "app" / "content" / "papers.json"

NOTES = {
    "1706.03762": dict(
        track="foundations", difficulty="intermediate",
        problem="Sequence transduction relied on recurrent or convolutional encoders with sequential computation.",
        motivation="Remove recurrence entirely to enable parallelisation and direct long-range attention.",
        math="Scaled dot-product attention: softmax(QK^T/sqrt(d_k))V; multi-head attention projects into h subspaces.",
        methodology="Encoder-decoder stacks of multi-head attention, position-wise feed-forward networks, residual connections and positional encodings.",
        datasets="WMT 2014 English-German and English-French translation.",
        results_summary="Reported strong BLEU with far less training time than prior architectures; the architecture became the standard backbone for language models.",
        limitations="Quadratic attention cost in sequence length; positional encoding generalisation is limited.",
        followups="Efficient attention, RoPE, FlashAttention, and decoder-only transformers.",
    ),
    "1707.06347": dict(
        track="rl", difficulty="intermediate",
        problem="Policy gradient methods are highly sensitive to step size and can collapse with a bad update.",
        motivation="Enable multiple epochs of minibatch updates while limiting policy drift.",
        math="Clipped surrogate min(r_t A_t, clip(r_t,1-eps,1+eps) A_t) with r_t = pi_new/pi_old.",
        methodology="Actor-critic with clipped objective, value loss and entropy bonus; comparison against TRPO and vanilla PG.",
        datasets="MuJoCo continuous control benchmarks and Atari.",
        results_summary="Reported comparable or better performance than TRPO with a simpler first-order implementation.",
        limitations="Sensitive to hyperparameters; on-policy sample inefficiency; clipping can bias the objective.",
        followups="PPO in RLHF, GRPO, and clipped variants for language models.",
    ),
    "1509.06461": dict(
        track="rl", difficulty="intermediate",
        problem="Q-learning overestimates action values when noise and function approximation interact.",
        motivation="Decouple action selection from value evaluation to reduce positive bias.",
        math="Target r + gamma Q(s', argmax_a Q(s',a;theta); theta^-) uses online weights for selection and target weights for evaluation.",
        methodology="Double DQN combined with experience replay and a target network; evaluated on Atari.",
        datasets="Atari 2600 benchmark.",
        results_summary="Reported more accurate value estimates and improved scores over DQN.",
        limitations="Still susceptible to other sources of bias; not a fix for all exploration problems.",
        followups="Dueling architectures, prioritized replay, Rainbow.",
    ),
    "1502.05477": dict(
        track="rl", difficulty="advanced",
        problem="Unconstrained policy updates can destroy performance.",
        motivation="Take the largest policy improvement step subject to a trust-region constraint.",
        math="Maximise E[log pi_new/pi_old * A] subject to E[KL(pi_old||pi_new)] <= delta, solved approximately with conjugate gradients.",
        methodology="Trust-region policy optimisation with line search and generalised advantage estimation.",
        datasets="MuJoCo continuous control tasks.",
        results_summary="Reported stable improvements across continuous control tasks.",
        limitations="Computationally heavier than first-order methods; second-order optimisation complexity.",
        followups="PPO as a simpler approximation.",
    ),
    "1506.02438": dict(
        track="rl", difficulty="advanced",
        problem="High-variance advantage estimates slow policy gradient learning.",
        motivation="Interpolate between one-step TD and Monte Carlo returns with a tunable parameter.",
        math="GAE(gamma,lambda) = sum_l (gamma lambda)^l delta_{t+l}, where delta_t = r_t + gamma V(s_{t+1}) - V(s_t).",
        methodology="Theoretical derivation plus empirical evaluation on continuous control.",
        datasets="MuJoCo continuous control tasks.",
        results_summary="Reported improved learning speed and stability when used with policy optimisation.",
        limitations="Requires a learned value function; tuning gamma and lambda is task-dependent.",
        followups="Standard component of PPO and RLHF implementations.",
    ),
    "1909.08593": dict(
        track="rlhf", difficulty="advanced",
        problem="Specifying desirable behaviour with a hand-written reward function is difficult for complex tasks.",
        motivation="Learn a reward model from human comparisons and optimise a policy against it.",
        math="Bradley-Terry preference likelihood sigma(r(x,y_1)-r(x,y_2)); KL-regularised policy optimisation.",
        methodology="Human comparisons on summarisation, continuation and stylistic tasks; reward model followed by policy optimisation.",
        datasets="Summarise from Human Feedback, BookCorpus-style continuations, StackExchange answers.",
        results_summary="Demonstrated that learned rewards can improve human-rated outputs on several tasks.",
        limitations="Small scale; reward model overoptimisation; high annotation cost.",
        followups="InstructGPT, RLHF pipelines, reward hacking research.",
    ),
    "2203.02155": dict(
        track="rlhf", difficulty="advanced",
        problem="Base language models do not reliably follow user instructions or align with safety requirements.",
        motivation="Combine supervised fine-tuning, preference modelling and PPO into a practical alignment pipeline.",
        math="SFT negative log-likelihood; Bradley-Terry reward loss; PPO objective with per-token KL penalty to the SFT policy.",
        methodology="Three-stage pipeline: demonstration SFT, reward model from ranked outputs, PPO optimisation; extensive evaluation on held-out prompts.",
        datasets="Human-annotated prompt/response and ranking datasets; 40 contractors per the paper.",
        results_summary="Reported that the aligned 1.3B model was preferred to the 175B base model on held-out prompts.",
        limitations="Alignment tax on some capabilities; annotator demographics; residual hallucination and safety failures.",
        followups="Constitutional AI, DPO, RLAIF, modern reasoning models.",
    ),
    "2305.18290": dict(
        track="rlhf", difficulty="intermediate",
        problem="RLHF requires training a reward model and running an expensive online RL loop.",
        motivation="Derive a direct preference objective that avoids explicit reward modelling and rollouts.",
        math="DPO loss -log sigma(beta log pi(theta)(y_w)/pi_ref(y_w) - beta log pi(theta)(y_l)/pi_ref(y_l)).",
        methodology="Analytical derivation from the KL-constrained RLHF optimum, then fine-tuning experiments on preference datasets.",
        datasets="AnthropicHH, StackExchange preferences, Reddit and IMDB-style datasets.",
        results_summary="Reported performance comparable to or better than PPO-based RLHF on preference tasks with a simpler pipeline.",
        limitations="Offline; sensitive to beta; can overfit length and superficial cues; implicit reward is prompt-relative.",
        followups="IPO, KTO, ORPO, SimPO, online/iterative DPO, GRPO.",
    ),
    "2402.03300": dict(
        track="reasoning", difficulty="advanced",
        problem="Open language models lagged on mathematical reasoning and lacked effective RL recipes.",
        motivation="Improve math reasoning with a maths-focused corpus and group-relative policy optimisation.",
        math="GRPO uses group-normalised rewards as advantages, removing the value network; ratio clipping similar to PPO.",
        methodology="Continued pretraining on a math corpus, SFT, then GRPO with rule-based rewards.",
        datasets="A MATH-oriented pretraining corpus and math instruction data described in the paper.",
        results_summary="Reported strong MATH benchmark performance and introduced GRPO as a memory-efficient alternative to PPO.",
        limitations="Dependence on verifiable math answers; limited transfer to open-ended tasks.",
        followups="DeepSeek-R1, verifiable-reward reasoning training.",
    ),
    "2501.12948": dict(
        track="reasoning", difficulty="advanced",
        problem="Reasoning behaviour typically depends on supervised chain-of-thought traces or heavy search.",
        motivation="Investigate whether pure reinforcement learning can elicit long reasoning traces.",
        math="GRPO with rule-based correctness and format rewards; no process reward model in the pure-RL setting.",
        methodology="Cold-start data followed by large-scale RL and rejection sampling; distillation to smaller models.",
        datasets="Reasoning-intensive math and coding problems with verifiable answers.",
        results_summary="Reported that reasoning patterns emerge through RL and that distilled models retain strong performance.",
        limitations="Long outputs increase inference cost; reward hacking and language mixing were observed and reported.",
        followups="Efficient reasoning, test-time compute scaling, safer verifiers.",
    ),
    "2212.08073": dict(
        track="alignment", difficulty="advanced",
        problem="Harmlessness training depends heavily on large human red-team datasets.",
        motivation="Use AI-generated feedback guided by a written constitution to reduce human labelling.",
        math="Self-critique and revision loops; preference modelling from AI feedback (RLAIF).",
        methodology="Two stages: supervised self-correction with constitutional principles, then RL from AI-generated preferences.",
        datasets="Constitution principles authored by the authors; generated critiques and revisions.",
        results_summary="Reported reduced harmfulness compared with a supervised baseline while using less human feedback.",
        limitations="Constitution design encodes values; AI feedback inherits model biases.",
        followups="RLAIF studies, constitutional benchmarks, scalable oversight.",
    ),
    "2110.14168": dict(
        track="evals", difficulty="intermediate",
        problem="Language models make arithmetic and reasoning mistakes on math word problems.",
        motivation="Train verifiers that score candidate solutions and use them to re-rank generations.",
        math="Outcome-supervised verifier trained to predict final-answer correctness; re-ranking over N samples.",
        datasets="GSM8K, a grade-school math word-problem dataset introduced in the paper.",
        results_summary="Reported that verification and re-ranking improved performance over single-sample greedy decoding.",
        limitations="Verifiers inherit limitations of the generator distribution; GSM8K is narrow in difficulty.",
        followups="Process reward models, math benchmarks, test-time compute scaling.",
    ),
    "2310.06770": dict(
        track="agents", difficulty="advanced",
        problem="Language models were evaluated on synthetic tasks far from real software engineering work.",
        motivation="Evaluate agents on real GitHub issues and executable test suites.",
        math="Task resolved if the patch passes the repository's FAIL_TO_PASS and PASS_TO_PASS tests.",
        methodology="Dataset construction from issue-resolving commits, execution harness in Docker containers, model patch evaluation.",
        datasets="SWE-bench (and the verified Lite subset released later).",
        results_summary="Reported low resolution rates for contemporary models, establishing a hard real-world agent benchmark.",
        limitations="Environment reproducibility and cost; dataset construction requires substantial engineering.",
        followups="SWE-bench Verified, SWE-agent, coding-agent evaluation frameworks.",
    ),
    "2307.13854": dict(
        track="agents", difficulty="advanced",
        problem="Web agents need realistic, reproducible environments beyond toy snapshots.",
        motivation="Build a fully self-hostable web environment with realistic tasks and programmatic success checks.",
        math="Success measured by environment state inspection and functional correctness checks, not string match.",
        methodology="Self-hosted websites with task templates and evaluators; human baselines and agent baselines.",
        datasets="WebArena task suite spanning e-commerce, forums, content management and git-based sites.",
        results_summary="Reported a large gap between human and agent success rates.",
        limitations="Limited site diversity; maintenance burden; evaluator coverage.",
        followups="WebVoyager, VisualWebArena, browser-agent safety evaluation.",
    ),
    "2308.03688": dict(
        track="agents", difficulty="intermediate",
        problem="LLM capabilities were measured mostly in single-turn settings, not as interactive agents.",
        motivation="Provide a unified benchmark spanning games, web, operating systems and embodied tasks.",
        math="Task success rate across environments with standardised observation/action interfaces.",
        methodology="Eight environments with unified APIs; evaluation of several LLM backbones as agents.",
        datasets="AgentBench suite (OS, DB, Knowledge Graph, card games, web shopping, etc.).",
        results_summary="Reported that models vary substantially across agent environments and lag behind humans.",
        limitations="Environment fidelity and prompt sensitivity; results depend on the agent scaffold.",
        followups="Agent reliability benchmarks, trajectory-level evaluation.",
    ),
    "2211.09110": dict(
        track="evals", difficulty="intermediate",
        problem="Language model evaluation was fragmented across isolated benchmarks with unclear methodology.",
        motivation="Provide a holistic, transparent and reproducible evaluation framework with multiple scenarios and metrics.",
        math="Multi-scenario reporting with normalisation and adaptation across benchmark suites.",
        methodology="Standardised adapter interface, seven scenarios, nine metrics, repeated evaluation of many models.",
        datasets="42 datasets spanning QA, reasoning, robustness, fairness, safety and efficiency.",
        results_summary="Reported fine-grained model rankings and highlighted trade-offs hidden by single-score leaderboards.",
        limitations="Rapidly ageing model set; evaluation cost; some scenarios have known contamination.",
        followups="HELM updates, modern leaderboard design, contamination-aware evaluation.",
    ),
    "2306.05685": dict(
        track="evals", difficulty="intermediate",
        problem="Reference-based metrics poorly capture conversational quality of chat models.",
        motivation="Study LLM-as-a-judge reliability at scale using MT-Bench and Chatbot Arena.",
        math="Pairwise agreement, agreement with human votes, and analyses of position and verbosity bias.",
        methodology="MT-Bench multi-turn questions judged by strong LLMs; Chatbot Arena human pairwise votes; systematic bias experiments.",
        datasets="MT-Bench question set and Chatbot Arena human votes.",
        results_summary="Reported that strong LLM judges can approximate human preferences but exhibit measurable biases.",
        limitations="Judge model dependence; preferences are not objective truth; arena selection effects.",
        followups="Judge calibration dashboards, bias-mitigated prompting, human-in-the-loop evaluation.",
    ),
    "2309.15217": dict(
        track="evals", difficulty="beginner",
        problem="RAG systems were evaluated with ad-hoc metrics that ignored retrieval quality.",
        motivation="Create a framework evaluating faithfulness, answer relevancy and context relevancy separately.",
        math="LLM-assisted scoring of claim entailment and question/context alignment.",
        methodology="Metric definitions with prompt-based evaluation and empirical validation against human judgments.",
        datasets="RAGAS synthetic evaluation data and question/answer pairs described in the paper.",
        results_summary="Reported measurable relationships between retrieval quality and generation faithfulness.",
        limitations="LLM judge noise; synthetic data assumptions; domain shift.",
        followups="RAG evaluation suites, claim-level verification.",
    ),
    "2009.01325": dict(
        track="rlhf", difficulty="advanced",
        problem="Optimising summarisation quality with supervised objectives misses what human readers value.",
        motivation="Collect human preferences on summaries and train a reward model for policy optimisation.",
        math="Pairwise reward-model likelihood with KL penalty against the supervised policy.",
        methodology="Human comparison collection, reward model training, policy optimisation and human evaluation.",
        datasets="Reddit posts and TL;DR summaries with human preference labels.",
        results_summary="Reported that preference-optimised policies produced summaries preferred to supervised baselines.",
        limitations="Small dataset; length bias; preference labels are noisy.",
        followups="InstructGPT and modern RLHF pipelines.",
    ),
    "1509.02971": dict(
        track="rl", difficulty="advanced",
        problem="Q-learning is unstable with continuous action spaces and function approximation.",
        motivation="Adapt actor-critic deterministic policy gradients to continuous control.",
        math="Deterministic policy gradient theorem; target networks; soft update tau; Ornstein-Uhlenbeck exploration noise.",
        methodology="Critic updates with target Q, actor updates via sampled gradients; MuJoCo evaluation.",
        datasets="MuJoCo continuous control tasks.",
        results_summary="Reported stable learning across continuous control tasks.",
        limitations="Brittle hyperparameters; overestimation bias addressed later by TD3.",
        followups="TD3, SAC.",
    ),
    "2307.09288": dict(
        track="post-training", difficulty="intermediate",
        problem="Open weights and reproducible alignment recipes were scarce for large language models.",
        motivation="Release a open foundation model with a documented SFT and RLHF pipeline and safety tooling.",
        math="SFT loss, reward modelling, PPO with KL penalty;Ghost Attention described for multi-turn control.",
        methodology="Pretraining, supervised fine-tuning, RLHF with rejection sampling and PPO; extensive safety evaluation.",
        datasets="Publicly described pretraining corpus, SFT and preference data.",
        results_summary="Reported competitive chat performance and released model weights and training details.",
        limitations="Licensing restrictions; residual safety issues; expensive training.",
        followups="Open post-training recipes, DPO-based alignment.",
    ),
    "2106.09685": dict(
        track="post-training", difficulty="beginner",
        problem="Full fine-tuning of large models is memory- and storage-intensive.",
        motivation="Freeze pretrained weights and learn small low-rank updates per task.",
        math="W = W0 + (alpha/r) B A with rank r << min(d,k).",
        methodology="Inject low-rank matrices into transformer projection layers; evaluate on language and vision tasks.",
        datasets="GLUE, GPT-2/3 language modelling, image classification benchmarks.",
        results_summary="Reported comparable quality to full fine-tuning with far fewer trainable parameters.",
        limitations="Rank choice is task-dependent; merging multiple adapters needs care.",
        followups="QLoRA, adapter fusion, PEFT libraries.",
    ),
    "2305.14314": dict(
        track="post-training", difficulty="intermediate",
        problem="Even LoRA fine-tuning needs a large GPU when the frozen base is stored in 16-bit.",
        motivation="Quantise the frozen base to 4-bit while training LoRA adapters in higher precision.",
        math="4-bit NormalFloat quantisation, double quantisation, paged optimisers, LoRA on quantised layers.",
        methodology="QLoRA fine-tuning of large models on a single GPU; evaluation across instruction-following benchmarks.",
        datasets="Instruction datasets described in the paper (e.g. Alpaca, FLAN, ShareGPT-style).",
        results_summary="Reported that a 65B model could be fine-tuned on a single 48GB GPU with little degradation.",
        limitations="Quantisation artefacts; still requires substantial GPU memory; not equivalent to full precision training.",
        followups="Widespread use of PEFT and quantised post-training.",
    ),
}


def fetch(ids: list[str]) -> dict[str, dict]:
    url = "https://export.arxiv.org/api/query?id_list=" + ",".join(ids) + "&max_results=" + str(len(ids))
    with urllib.request.urlopen(url, timeout=60) as resp:
        xml = resp.read()
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml)
    out = {}
    for entry in root.findall("a:entry", ns):
        raw_id = entry.findtext("a:id", "", ns).split("/abs/")[-1]
        base_id = re.sub(r"v\d+$", "", raw_id)
        authors = [a.findtext("a:name", "", ns) for a in entry.findall("a:author", ns)]
        out[base_id] = {
            "arxiv_id": base_id,
            "title": " ".join(entry.findtext("a:title", "", ns).split()),
            "authors": authors,
            "published": entry.findtext("a:published", "", ns)[:10],
            "updated": entry.findtext("a:updated", "", ns)[:10],
            "venue": (entry.findtext("arxiv:journal_ref", "", ns) or "arXiv preprint").strip(),
            "abstract": " ".join(entry.findtext("a:summary", "", ns).split()),
            "official_url": f"https://arxiv.org/abs/{base_id}",
            "pdf_url": f"https://arxiv.org/pdf/{base_id}",
        }
    return out


def main():
    meta = fetch(list(NOTES))
    missing = set(NOTES) - set(meta)
    if missing:
        raise SystemExit(f"arXiv metadata missing for: {sorted(missing)}")
    papers = []
    for arxiv_id, note in NOTES.items():
        papers.append({**meta[arxiv_id], **note, "code_url": ""})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(papers, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {len(papers)} verified papers to {OUT}")


if __name__ == "__main__":
    main()
