## Concept

Deep RL needs systematic exploration because random action noise is inefficient in large state spaces. Intrinsic motivation, count-based bonuses and ensembles provide directed exploration.

## Mathematics

Intrinsic reward r_int = bonus(novelty). Count-based methods use 1/sqrt(n(s)), prediction-error methods use model loss, and disagreement methods use ensemble variance.

## Real-world engineering application

Compare exploration strategies under a fixed environment-step budget. Plot coverage of the state space as well as extrinsic reward.

## Implementation notes

```python
bonus = 1/math.sqrt(counts[state] + 1)
```

## Failure analysis and debugging

Intrinsic reward overwhelming extrinsic reward. Rewarding irreducible noise (the 'noisy TV' problem). Comparing methods with different exploration budgets.

## References and further reading

Pathak et al. ICM arXiv:1705.05363; Burda et al. RND arXiv:1810.12894.

## Experiment

Open the interactive visualisation attached to this lesson (type: `bandit_curves`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
