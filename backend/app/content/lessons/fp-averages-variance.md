# 2. Averages, surprises and why one try is not enough

## A story to start

Two children, Asha and Ben, each throw five darts at a target. Asha's darts land at distances 1, 1, 1, 1, 1 cm from the bullseye. Ben's land at 0, 0, 0, 0, 5 cm.

Who is the better thrower?

If we use the **average** distance, Asha scores 1 cm and Ben scores 1 cm — a tie. But Asha is steady and Ben is usually brilliant with one bad throw. The average alone threw away the most interesting fact.

This chapter is about two ideas that fix that: **variance** (how much things wobble) and **standard error** (how much an average wobbles when we repeat the measurement). Almost every mistake in AI evaluation is a failure to notice one of these.

## Step 1: an average is a summary, not the whole story

Suppose you walk into a room and measure five people's heights: 150, 160, 170, 180, 190 cm. The average is

$$
\frac{150+160+170+180+190}{5} = 170 \text{ cm}.
$$

The average tells you the "centre" of the data. It does not tell you that nobody is exactly 170 cm, nor that the shortest is 150 and tallest 190.

An average is like the centre dot on a map — useful for navigation, useless if you need to know whether the roads are bumpy.

## Step 2: measure the wobble

For each height, ask: how far is it from the average?

- 150 is 20 below → difference $-20$
- 160 is 10 below → $-10$
- 170 is 0
- 180 is 10 above → $+10$
- 190 is 20 above → $+20$

If we just average these differences we get 0 — the positives and negatives cancel. That is not helpful. So we **square** each difference before averaging. Squaring makes everything positive and makes big misses matter more:

$$
(-20)^2=400,\ (-10)^2=100,\ 0,\ 100,\ 400.
$$

The average of these is $200/2$? No — the average is $(400+100+0+100+400)/5 = 200$. This number is called the **variance**.

Variance is in "squared centimetres", which is hard to picture. Taking the square root gives the **standard deviation**: $\sqrt{200}\approx14.1$ cm. Now we can say: "heights are typically about 14 cm away from the average."

The three steps — difference, square, average, square root — are worth memorising because they appear everywhere in machine learning.

## Step 3: why squares, not absolute values?

You might ask why we square instead of just ignoring the minus sign. There are two reasons:

1. Squaring is smooth. If you shift a data point a tiny bit, the squared difference changes gently. This makes the mathematics well-behaved when we later *optimise* things.
2. Squaring punishes big surprises. A miss of 20 counts four times as much as a miss of 10, which often matches what we care about: one catastrophic error is worse than ten small ones.

Absolute differences are also used sometimes, especially when outliers should not dominate. But squares are the default because they play nicely with gradients, which we will meet in chapter 4.

## Step 4: the average itself is random

Now the crucial idea. Suppose you ask five people their heights, compute the average, then ask five *different* people and compute again. You will get two different averages.

So the average is not a fixed number — it is itself a random quantity that wobbles from sample to sample.

How much does it wobble? There is a beautiful result:

$$
\text{standard error of the average} = \frac{\text{standard deviation}}{\sqrt{n}}.
$$

If heights have standard deviation 14 cm and you sample 5 people, the standard error is $14/\sqrt{5}\approx6.3$ cm. With 100 people it is 1.4 cm.

Read the formula carefully: the wobble shrinks with the **square root** of the sample size. To make your measurement twice as precise you need four times as much data. To make it ten times more precise you need a hundred times as much data.

This is the square-root law, and it is the reason small benchmarks cannot settle close comparisons.

## Step 5: a worked example with a coin

A fair coin gives 1 for heads and 0 for tails. The true average is 0.5 and the standard deviation is 0.5.

Toss it 10 times. The standard error of your average is $0.5/\sqrt{10}\approx0.16$. So getting 0.7 heads (7 out of 10) is completely ordinary — it is only about one standard error from 0.5.

Toss it 1000 times. The standard error is $0.5/\sqrt{1000}\approx0.016$. Getting 0.7 heads now would be more than twelve standard errors away — essentially impossible for a fair coin. You would rightly suspect the coin.

The same logic decides whether a model improvement is real. A 2-point gain on 50 cases is like 7 heads in 10 tosses: noise. A 2-point gain on 10,000 cases can be decisive.

## Step 6: the bootstrap — measuring wobble without formulas

Sometimes the formula for the wobble is hard. There is a wonderfully simple trick called the **bootstrap**.

Imagine your 5 measured heights are written on 5 cards. Put them in a hat, draw one card, write its number, put it back, and repeat 5 times. Compute the average of your 5 draws. Do this 2000 times. The spread of those 2000 averages estimates how much the true average wobbles.

Why does this work? Because the cards in your sample are your best guess at what the whole population looks like. Drawing from them with replacement mimics drawing fresh people from the world.

This is not magic and it has limits: if your sample is badly biased (say you only measured basketball players), bootstrapping will confidently give you a precise but wrong answer. Precision is not accuracy.

## Step 7: expectation and variance for a random variable

Let $X$ be a random variable, like the number of heads in one toss.

The **expectation** is the weighted average:

$$
\mathbb{E}[X] = \sum_{\text{values }v} v \times P(X=v).
$$

For a fair coin coded 1/0: $1\times0.5 + 0\times0.5 = 0.5$.

The **variance** is the expected squared distance from that expectation:

$$
\operatorname{Var}(X) = \mathbb{E}\big[(X-\mathbb{E}X)^2\big].
$$

For the coin: $(1-0.5)^2\times0.5 + (0-0.5)^2\times0.5 = 0.25$.

A useful rule: expectation is **linear**, meaning

$$
\mathbb{E}[X+Y] = \mathbb{E}[X] + \mathbb{E}[Y]
$$

even if $X$ and $Y$ are dependent. Variance is *not* linear unless the variables are independent. This asymmetry shows up constantly in RL, where returns are sums of rewards.

## Step 8: why evaluation needs paired comparisons

Suppose two models answer the same 100 questions. Model A gets 80 right, model B gets 78 right. Is A better?

If we treat the two scores as independent measurements, the wobble of the difference is large. But the *same questions* were used. If a question is hard, both models likely miss it; if easy, both likely get it. That shared difficulty cancels when we look at the difference.

So we examine only the **disagreements**: questions A got right and B missed, versus questions B got right and A missed. If A wins 12 and B wins 10, the difference is 2 out of 22 disagreements — weak evidence. If A wins 20 and B wins 2, the difference is decisive.

This is the idea behind McNemar's test, and it is why we save per-case results instead of only aggregate scores.

## A tiny experiment you can do

Roll a die 5 times and record the average. Ask a friend to do the same. Compare. Now each of you rolls 100 times and compare again. The second pair of averages will be much closer — not because you got luckier, but because the square-root law squeezed the wobble.

## Common misunderstandings

- "A bigger sample always gives a bigger average." No — it gives a more *stable* estimate of the same true average.
- "Standard deviation and standard error are the same." Standard deviation describes one data point; standard error describes the average of many.
- "If the average is 0.7, a single try is probably 0.7." For a 0/1 outcome, a single try is always 0 or 1.
- "Noise averages out, so I can stop after 10 tries." It averages out slowly — as $1/\sqrt{n}$.

## Where this leads

- **Monte Carlo methods** estimate values by averaging sampled returns; their accuracy follows exactly the formula above.
- **Policy gradients** suffer from high variance; baselines and GAE are variance-reduction tools.
- **Evaluation** reports confidence intervals because every score is a noisy average.
- **Reward hacking** often shows up as a slow drift in an average that looks fine on ten examples.

## Glossary

- **Variance**: average squared distance from the mean.
- **Standard deviation**: square root of variance, in original units.
- **Standard error**: standard deviation of an *estimate* like the mean; shrinks as $1/\sqrt{n}$.
- **Bootstrap**: estimating wobble by resampling your own data with replacement.
- **Paired comparison**: comparing two systems on the same cases so shared difficulty cancels.

## References

- The `monte_carlo` experiment in this platform plots the running mean converging.
- Efron & Tibshirani, *An Introduction to the Bootstrap* (1993).
