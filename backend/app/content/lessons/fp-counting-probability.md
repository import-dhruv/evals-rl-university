# 1. A bag of marbles: counting, chance and probability

## A story to start

Imagine a cloth bag with ten marbles. Seven are red and three are blue. You cannot see inside. You reach in, mix, and pull one marble out. Before you look, what can you say?

You cannot say *which* marble you will get. But you can say something very precise about what is *likely*: because seven of the ten marbles are red, you would expect red about seven times out of ten if you did this again and again.

That sentence — "about seven times out of ten when we repeat many times" — is the whole idea of **probability**. Everything else in this course grows out of it.

## Step 1: counting things we can see

Probability begins with counting. If a bag has 10 marbles and 7 are red, we write:

- number of red marbles = 7
- number of all marbles = 10

The **fraction** of red marbles is 7 out of 10, written $7/10$ or $0.7$.

A fraction is just a way of comparing a part to a whole. If you ate 2 of 8 biscuits, you ate $2/8 = 1/4$ of them. Probability uses exactly this idea: it compares the number of ways something can happen to the number of all possible equally likely things that could happen.

We say:

$$
P(\text{red}) = \frac{\text{ways to get red}}{\text{all equally likely ways}} = \frac{7}{10}.
$$

The symbol $P(\text{red})$ is read as "the probability of red". It is a number between 0 (impossible) and 1 (certain).

## Step 2: why "equally likely" matters

The counting trick only works when every outcome is equally likely. Seven red marbles and three blue marbles of the same size and weight give ten equally likely marbles.

If the red marbles were much larger and easier to grab, the fraction $7/10$ would be wrong. The real probability would depend on how much easier red marbles are to pick. This is a deep point that even advanced students forget: a probability model is an *assumption about the world*, not a fact handed down from the sky.

Whenever someone gives you a probability, ask: "What are they assuming is equally likely?"

## Step 3: repetition makes probability visible

Pull one marble, note its colour, put it back, mix, and repeat. Do this 100 times. You will not get exactly 70 red every time. You might get 68, 73, 65.

But as the number of pulls grows, the **fraction** of red pulls settles closer and closer to 0.7. This settling is called the **law of large numbers**.

Think of it like this: each single pull is noisy, like a wobbly ruler. Many pulls together average out the wobble. Nothing about a single pull becomes more predictable; only the *average* becomes more reliable.

This is why evaluation needs many test cases. One question answered correctly tells you almost nothing. A thousand questions tell you something useful.

## Step 4: events, not just marbles

An **event** is a description of outcomes we care about. "The marble is red" is an event. "The marble is not blue" is another event. In fact those two events are the same here, because there are only two colours.

We can combine events:

- **or**: red *or* blue. Since every marble is one of those, $P(\text{red or blue}) = 1$.
- **and**: red *and* striped. If 2 marbles are red and striped, $P(\text{red and striped}) = 2/10$.
- **not**: not red. Since 3 are blue, $P(\text{not red}) = 3/10$.

Notice that $P(\text{red}) + P(\text{not red}) = 1$. Something either happens or it does not. This "adds up to one" rule is a powerful checking tool: if your probabilities do not add to 1, you have missed or double-counted an outcome.

## Step 5: when one thing changes another — conditional probability

Now a twist. Suppose the bag is one of two bags, chosen by a coin flip:

- Bag A: 9 red, 1 blue
- Bag B: 1 red, 9 blue

You pick a bag, then pick a marble, and it is red. What is the probability you picked Bag A?

Before seeing the marble, each bag had probability $1/2$. Seeing red gives you **evidence**. The question "probability of Bag A *given* that we saw red" is a **conditional probability**, written

$$
P(\text{Bag A} \mid \text{red}).
$$

The vertical bar means "given that".

Let's compute it with counting, slowly:

1. Imagine repeating this experiment 200 times. About 100 times you get Bag A, 100 times Bag B.
2. From Bag A, about $100 \times 9/10 = 90$ pulls are red.
3. From Bag B, about $100 \times 1/10 = 10$ pulls are red.
4. So red happens about $90 + 10 = 100$ times in total.
5. Of those 100 red pulls, 90 came from Bag A.

So $P(\text{Bag A}\mid\text{red}) = 90/100 = 0.9$.

This is **Bayes' rule** in its simplest form: evidence changes which explanation is likely. The formal version is

$$
P(A\mid B) = \frac{P(B\mid A)\,P(A)}{P(B)}.
$$

Read it as: "the chance of explanation A after seeing evidence B equals how well A predicted B, times how likely A was before, divided by how often B happens at all."

The three pieces have names:

- $P(A)$ is the **prior** — what you believed before.
- $P(B\mid A)$ is the **likelihood** — how surprising the evidence is if A were true.
- $P(A\mid B)$ is the **posterior** — what you believe after.

## Step 6: independence

Two events are **independent** if knowing one tells you nothing about the other. Flipping a coin and rolling a die are independent: the coin does not care about the die.

For independent events, $P(A \text{ and } B) = P(A)\times P(B)$. If a coin has 1/2 chance of heads and a die has 1/6 chance of a six, the chance of both is $1/12$.

Independence is an assumption, often false in the real world. Rain and wet grass are not independent. Two exam questions testing the same fact are not independent. In AI evaluation, test cases that are near-duplicates are not independent — counting them as separate evidence makes you overconfident.

## Step 7: random variables

A **random variable** is a label we attach to an uncertain outcome. Instead of saying "the marble is red", we say "let $X$ be 1 if the marble is red, 0 otherwise". Then $X$ is a random variable.

Why do this? Because numbers can be added and averaged, colours cannot. Once every outcome is a number, we can ask powerful questions:

- What is the **average** value of $X$? (its **expectation**)
- How much does it **wobble**? (its **variance**)

For our marble bag, $X=1$ with probability 0.7 and $X=0$ with probability 0.3, so the expected value is

$$
\mathbb{E}[X] = 0.7\times 1 + 0.3\times 0 = 0.7.
$$

The expectation is not the value you will get on any single pull — you never get 0.7 marbles. It is the long-run average if you repeated forever. That distinction matters enormously.

## A tiny experiment you can do

Put 7 red and 3 blue objects in a bag. Pull 10 times with replacement and record the fraction red. Do it again. Write down both fractions. They will differ. Now imagine 1000 pulls. The wobble shrinks. This is the same phenomenon that makes a 10-question quiz unreliable and a 1000-question benchmark trustworthy.

## Common misunderstandings

- "Probability 0.7 means it will be red 7 times in the next 10." No — it means about 7 times in a very long run. Ten tries can give 5 or 9.
- "After five reds, blue is due." No, if you replace the marble each time the bag has not changed. This is the gambler's fallacy.
- "Most likely explanation is the one with the biggest likelihood." Not necessarily — you must multiply by the prior. A rare disease with a good test is still rare.
- "Independent means unrelated in every way." It means only that knowing one does not change the probability of the other.

## Where this leads

Everything later is built from these bricks:

- **Reinforcement learning** is about uncertain rewards, so we need expectation and variance.
- **Evaluation** is about estimating a true score from a sample, so we need the law of large numbers.
- **Reward models** turn preferences into probabilities, so we need Bayes and the logistic function.
- ** Agents** act under uncertainty, so they need conditional probability.

If you understand the marble bag, you already understand the hardest part of the mathematics. The symbols later are just shorthand for counting.

## Glossary

- **Probability**: a number from 0 to 1 describing how likely an outcome is in the long run.
- **Event**: a set of outcomes we care about.
- **Conditional probability**: probability after learning new information.
- **Prior / likelihood / posterior**: belief before, strength of evidence, belief after.
- **Independent**: knowing one event does not change the chance of the other.
- **Random variable**: a number whose value depends on chance.
- **Expectation**: the long-run average value.

## References

- Grimmett & Welsh, *Probability: An Introduction* (first chapters).
- The marble-bag simulation is implemented in the `monte_carlo` experiment in this platform.
