# 16. Agents, tools and long tasks: reliability from first principles

## A story to start

A robot must make a cup of tea. It must find the kettle, fill it, boil it, find a cup, add tea, pour water, stir. Each step usually works, but not always.

If each of the eight steps succeeds with 95% probability, what is the chance the whole task succeeds? Multiply: $0.95^8 \approx 0.66$. About two attempts in three.

This is the central fact about long tasks: small per-step errors multiply. An agent that looks reliable in a short demo can be unreliable over a long job.

## Step 1: an agent is a loop

An agent is not a single answer. It is a loop:

1. Look at the current situation.
2. Decide what to do next — possibly call a tool.
3. Act.
4. Observe the result.
5. Repeat until done or out of time.

The **trajectory** is the full diary of these steps. Evaluating only the final answer is like grading a journey only by whether the traveller arrived — you miss that they drove through a wall.

## Step 2: what to measure

Three layers:

- **Outcome success**: did the task finish correctly?
- **Process quality**: was the path efficient and safe?
- **Tool accuracy**: were the right tools called with valid arguments?

A glowing report that says "done" is not evidence. Check the environment's actual state: did the file change, did the test pass, did the shopping cart get updated?

## Step 3: compounding reliability

If a task needs $L$ steps each succeeding with probability $q$, end-to-end success is roughly $q^L$. At $q=0.99$ and $L=100$, success is only about 37%.

In practice failures are correlated — one misunderstanding can ruin many steps — so the simple product is optimistic. But it teaches the right lesson: improving each step a little can improve the whole task a lot.

Measure success separately for short, medium and long tasks. A single average hides collapse at long horizons.

## Step 4: recovery

A good agent does not just avoid mistakes; it notices and recovers. If a tool times out, it should try a different approach rather than repeat the same call forever.

Define a recovery event: the agent encountered a failure, changed its plan, and still finished. Recovery rate is recovered failures divided by all failures. Count the cost of recovery too — an agent that recovers after 200 wasted steps may be worse than one that fails quickly.

## Step 5: memory

Long tasks require remembering facts from early steps. Test memory by injecting a unique fact at step 5 and asking the agent to use it at step 50. Include distractors so parroting is not enough.

If the agent cannot see the whole history (a limited context window), give it external memory — notes it writes and reads. A lack of memory is often misdiagnosed as lack of reasoning.

## Step 6: environments must be reproducible

To compare agents, freeze:

- initial state and random seed,
- tool versions and fixtures,
- timeouts,
- scoring rules.

Run a scripted "oracle" policy first. If the oracle fails or behaves differently across runs, the environment is broken, and any agent result is meaningless.

## Step 7: failure clustering

When 100 runs fail, do not look at them one by one forever. Cluster by the *first* divergence from a successful path. Typical clusters: wrong tool chosen, malformed arguments, stale memory, failure to recover, premature stopping.

A cluster covering 40% of failures is a bigger opportunity than a two-point aggregate improvement. This is why trajectory logs matter.

## Step 8: statistical care

A reliability claim from 20 runs is very uncertain. With 1000 runs at 90% success the interval is still a couple of points wide. For 1000 executions, report the interval and the cost per successful task.

## A tiny experiment you can do

Take eight coins, each representing a step with 95% success (use a die or random number). Simulate 100 tasks. Count how many complete all eight steps. You will see the compounding effect directly.

## Glossary

- **Agent**: a loop that observes, acts and uses tools.
- **Trajectory**: recorded sequence of states, actions and observations.
- **Recovery**: changing plan after a failure and still succeeding.
- **Compounding failure**: per-step errors multiplying over a long task.

## References

- SWE-bench, arXiv:2310.06770.
- WebArena, arXiv:2307.13854.
- AgentBench, arXiv:2308.03688.
