# Deep dive: Bellman operators and convergence proofs

## The operators

For a policy $\pi$, the Bellman expectation operator is

$$
(T^\pi V)(s)=\sum_a\pi(a|s)\sum_{s'}P(s'|s,a)\big[R(s,a,s')+\gamma V(s')\big].
$$

The optimality operator is

$$
(T V)(s)=\max_a\sum_{s'}P(s'|s,a)\big[R(s,a,s')+\gamma V(s')\big].
$$

Every dynamic-programming and TD algorithm is an approximation or sample-based version of one of these operators.

## Contraction proof

For $\gamma<1$, $T^\pi$ is a $\gamma$-contraction in the sup norm. For any $V,U$:

$$
\begin{aligned}
|(T^\pi V)(s)-(T^\pi U)(s)|
&\le \sum_a\pi(a|s)\sum_{s'}P(s'|s,a)\gamma|V(s')-U(s')| \\
&\le \gamma\|V-U\|_\infty.
\end{aligned}
$$

Taking the max over $s$ gives $\|T^\pi V-T^\pi U\|_\infty\le\gamma\|V-U\|_\infty$. The same argument works for $T$ because $|\max_a x_a-\max_a y_a|\le\max_a|x_a-y_a|$. By Banach's fixed-point theorem, repeated application converges to a unique fixed point at rate $\gamma^k$. After $k$ iterations,

$$
\|V_k-V^*\|_\infty\le\gamma^k\|V_0-V^*\|_\infty.
$$

## Policy evaluation and improvement

Policy evaluation applies $T^\pi$ until convergence. Policy improvement sets $\pi'(s)=\arg\max_a Q^\pi(s,a)$. The policy improvement theorem states that $Q^\pi(s,\pi'(s))\ge V^\pi(s)$ for all $s$, so $\pi'$ is at least as good. Policy iteration alternates the two and converges in finitely many policies for finite MDPs. Value iteration applies $T$ directly and is equivalent to one improvement step followed by one evaluation step.

## Worked 2-state example

States $s_1,s_2$, one action each, $P(s_1|s_1,a)=1$, reward 0; $P(s_2|s_1,a)=1$ would be invalid. Use a chain: from $s_1$, a=right goes to $s_2$ with reward 1; from $s_2$, any action stays with reward 0. $\gamma=0.9$. Start $V_0=(0,0)$.

$V_1(s_2)=0$, $V_1(s_1)=1+0.9\cdot 0=1$.
$V_2(s_1)=1+0.9\cdot V_1(s_2)=1$; $V_k(s_1)=1$ for all $k\ge1$. Fixed point $V^*=(1,0)$. The error after one iteration is already zero because the horizon collapses.

Now add a self-loop at $s_1$ with reward 0.5 alongside the move to $s_2$ with reward 1; $P=0.5$ each. Then $V_{k+1}(s_1)=0.5(0.5+0.9V_k(s_1))+0.5(1+0.9\cdot0)$, yielding $V^*=(0.5(0.5)+0.5(1))/(1-0.45)=0.75/0.55\approx1.36$. Iterates approach geometrically with ratio 0.45.

## Complexity

A full sweep over $|\mathcal{S}||\mathcal{A}|$ state-action pairs costs $O(|\mathcal{S}|^2|\mathcal{A}|)$ with a tabular transition model. Sparse models reduce this to $O(\sum_{s,a}\mathrm{nnz}(P_{s,a}))$. The number of sweeps is $O(\log(1/\theta)/\log(1/\gamma))$. This is why dynamic programming is feasible for gridworlds but not for Atari.

## Failure modes

Transition rows that do not sum to 1 violate the contraction proof. Treating terminal states as non-absorbing creates infinite reward loops — verify with a scripted policy. Stopping on a single state's change rather than the sup-norm residual gives a false convergence signal. Ties in argmax resolved inconsistently across runs make policies incomparable.

## Connection to learning algorithms

Q-learning is stochastic approximation on $T$: the sample $r+\gamma\max Q(s',a')$ is an unbiased-ish estimate of the target (biased upward by max noise). SARSA applies $T^\pi$ for the behavioural policy. Value iteration uses the exact model. Understanding which operator is being approximated tells you what convergence to expect.

## Experiment in this platform

Run `value_iteration` and `policy_iteration` on the 4x4 gridworld with identical gamma. Compare iteration counts and policies, then set gamma to 0.99 and observe the changed value landscape and slower residual decay. Explain the contraction factor in your written answer.

## References

- Sutton & Barto, *Reinforcement Learning: An Introduction*, Ch.4.
- Bellman, R. E., *Dynamic Programming* (1957).
