# Deep dive: reward hacking and overoptimisation

## Proxy vs true reward

Let $R(x,y)$ be true quality and $\hat R(x,y)=R(x,y)+\epsilon(x,y)$ a learned proxy with exploitable gap $\epsilon$. Optimisation pressure $K$ (gradient steps, best-of-$K$, KL budget) increases the policy's preference for outputs where $\epsilon$ is large. Proxy reward rises; true reward rises at first and then falls. This is Goodhart's law formalised.

## Overoptimisation curves

Empirically, plot gold reward against proxy reward at increasing KL from the reference. The curve is often well fit by

$$
R_{gold}(K)=R_{max}-a\,\mathrm{KL}^b
$$

after an initial rising phase. The location of the peak depends on reward-model quality and the diversity of the preference data. A better reward model shifts the peak to higher KL — it does not remove the phenomenon.

## Why scaling best-of-N worsens it

Best-of-$N$ selects the output maximising $\hat R$. Even with an unbiased proxy, the selected $\hat R$ is the maximum of $N$ noisy values, so its expected error grows with $N$ (the winner's curse). The gold quality of selected outputs can therefore decline as $N$ grows if the proxy has systematic blind spots.

## Detection signals

1. **Proxy–gold gap** on a held-out human-labelled set that training never touches.
2. **KL divergence** from the reference; rapid growth is a warning.
3. **Length and format drift** — a classic exploitable surface.
4. **Repetition and degeneracy** measured by n-gram diversity.
5. **Reward-model ensemble disagreement** — high variance indicates OOD outputs.
6. **Adversarial probes** designed for known reward blind spots.

No single signal is sufficient: use a control chart with thresholds set from a safe baseline.

## Mitigations

- Increase KL penalty $\beta$ or use an explicit KL budget.
- Early-stop at the peak on gold evaluation, not proxy.
- Use multiple reward models and penalise disagreement.
- Keep a verifier or rule-based checker for objective aspects.
- Add adversarial preference data covering known exploits.
- Restrict output length or format where these are not task requirements.

## Worked example

Proxy reward rises from 0.2 to 0.9 as KL grows from 0 to 0.5 nats/token. Gold human score peaks at KL 0.15 (score 0.72), then falls to 0.58 at KL 0.5. The proxy-gold gap grew from 0.05 to 0.32. A release gate based only on proxy reward would ship a 14-point degradation. A gate on gold score and KL would have stopped at 0.15.

## Reward model generalisation

Overoptimisation is worse when policy outputs drift outside the reward model's training distribution. Measure OOD-ness with embedding distance to the preference data, and evaluate the reward model on responses from each policy checkpoint. A reward model that was 85% accurate on SFT outputs may be 60% on heavily optimised outputs.

## Experiment in this platform

Run the reward-hacking visual at gap 0.3 and 0.8. Record peak true reward, pressure at peak and final overoptimisation drop. Then implement `overoptimisation_drop` in the coding exercise. Write an explanation connecting the KL penalty to the shape of the curve.

## References

- Amodei et al., *Concrete Problems in AI Safety*, arXiv:1606.06565.
- Gao et al., *Scaling Laws for Reward Model Overoptimization*, arXiv:2210.10760.
- Skalse et al., *Defining and Characterizing Reward Hacking*, arXiv:2209.13085.
