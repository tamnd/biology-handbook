---
title: The final size of an outbreak
---

The last bed is empty. You walk through the school of 1,000 with a list and ask each person, "Were you ill?" Two hundred say no. Nobody protected them. Can you know their number before the outbreak, without running the model for sixty days?

Kermack and McKendrick put the question in this way: does an epidemic end only when no susceptible people are left, or can the rates of infection and recovery end it earlier? Their answer: "An epidemic, in general, comes to an end, before the susceptible population has been exhausted." [@mactutorepidemics] Here is why, in four steps.

::: derivation der:f5-10-final-size (How many are left) {lean="none: solves the equations of a model; the statement for Lean is prop:f5-10-final-size"}
*Step 1: drop the time.* We want to know where the outbreak ends, not when. So divide the first equation of the model by the third:

$$ \frac{\mathrm{d}S}{\mathrm{d}R} = \frac{-\beta S I/N}{\gamma I} = -\frac{R_0}{N} S. $$

The number $I$ is gone. For each person who recovers, $S$ loses the same share of itself.

*Step 2: solve it.* This is the equation of decay from Chapter 3, Rates of change, with $R$ in the place of time. Divide by $S$ and integrate. The integral of $1/S$ is $\ln S$, and $R$ begins at 0:

$$ \ln \frac{S}{S(0)} = -\frac{R_0}{N} R, \qquad S = S(0)\, e^{-R_0 R/N}. $$

*Step 3: go to the end.* $I$ must go to 0, for otherwise $\gamma I$ would fill the box $R$ for ever, and $R$ cannot pass $N$. So at the end everybody is in $S$ or in $R$. Call $z$ the share of all people who were ill: at the end $R = zN$ and $S = (1 - z)N$.

*Step 4: put it together.* Let nearly everybody be susceptible at the start, so that $S(0)$ is close to $N$. Then step 2 reads

$$ 1 - z = e^{-R_0 z}. $$
:::

Step 2 holds the answer to the question of the chapter. $S$ is its starting number times an exponential. $R$ can never be more than $N$, so the exponential is never less than $e^{-R_0}$, and that is above zero. **The box of the susceptible does not empty.** The disease runs out of ill people before it runs out of healthy ones.

In words: when few susceptible people are left, most ill people get well without having met one.

The share $z$ is the **final size** of the outbreak. It stands on both sides of the last equation, and school algebra does not get it out. But you can catch it by guessing. Write the equation as $z = 1 - e^{-R_0 z}$, put a guess in on the right, and take what comes out as the next guess.

::: example ex:f5-10-iteration (Four fifths of the school)
For $R_0 = 2$, start from the guess 0.5. The right side gives $1 - e^{-2 \times 0.5} = 1 - 0.368 = 0.632$. Put 0.632 in, and so on:

| Guess 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 0.632 | 0.718 | 0.762 | 0.782 | 0.791 | 0.794 | 0.796 |

The numbers settle at $z = 0.797$. So about 797 of 1,000 people will have been ill and 203 will not. The run gave 800 and 200: it had ten ill people at the start, which gives a little extra.
:::

Was four fifths your guess? Many people say "everybody", because two new cases for each case sounds like a flood without end.

## A small outbreak or a large one

What if $R_0$ is smaller? Draw both sides, as in @fig:f5-10-final-size (a). The left side is a straight line, and the right side is a curve that bends over. They always meet at $z = 0$, where nobody was ill. Do they meet a second time?

::: figure fig:f5-10-final-size {fig=f5-10-final-size width=1 alt="Panel a: the straight line z and two curves 1 minus e to the minus R nought z, from z 0 to 1. The curve for R nought 2 starts steeper than the line, bends and crosses it at a filled dot at z 0.80. The curve for R nought 0.8 lies below the line from the start and meets it at 0 only. Panel b: final share infected z against R nought from 0 to 5. It is 0 up to 1, then rises steeply: 0.58 at 1.5, 0.80 at 2, 0.94 at 3, 0.99 at 5."}
(a) The final size is the place where the curve meets the line. (b) The final size for each $R_0$. Below 1 there is no outbreak. Above 1 it grows fast, and it never reaches 1.
:::

::: proposition prop:f5-10-final-size (When there is an outbreak, and how large)
Let $R_0$ be above 0, and let nearly everybody be susceptible at the start. The equation

$$ z = 1 - e^{-R_0 z} $$

has a solution with $z$ above 0 exactly when $R_0$ is above 1. There is then only one such solution, it is below 1, and the share left over, $1 - z$, is smaller than the share $1/R_0$ at the threshold.
:::

::: proof
Let $f(z) = 1 - e^{-R_0 z} - z$, so that a solution is a zero of $f$. We know $f(0) = 0$. The slope is $f'(z) = R_0 e^{-R_0 z} - 1$. It gets smaller all the way as $z$ grows.

*$R_0$ is 1 or less.* The slope at 0 is $R_0 - 1$, which is 0 or less, and after that it is below 0. So $f$ falls from 0 and has no zero with $z$ above 0.

*$R_0$ is above 1.* The slope at 0 is above 0, so $f$ first rises above 0. It becomes 0 once, where $e^{-R_0 z} = 1/R_0$, and there $f$ has its top. After the top $f$ falls, and $f(1) = -e^{-R_0}$ is below 0. So $f$ crosses 0 exactly once between the top and 1. At this crossing the slope is below 0, so $R_0 e^{-R_0 z} < 1$. Since $e^{-R_0 z} = 1 - z$, this says $1 - z < 1/R_0$.
:::

The last line is the overshoot of the section before: an outbreak always ends *below* its threshold. For that reason a second outbreak cannot follow at once. A new ill person who arrives in the school finds 200 susceptible people, and an outbreak needs more than 500.

::: remark rem:f5-10-large-r (Two limits)
*Close to 1.* For $R_0 = 1.1$ the final size is 0.18, and for 1.05 it is 0.09. A small step over the threshold gives a small outbreak. *Far above 1.* For $R_0 = 5$ it is 0.993. For $R_0 = 15$ the share left is $e^{-15}$, less than one person in a million. "The box does not empty" is then a statement about an average and not about a town: in a town of 50,000 the model leaves nobody.
:::

::: simulation sim:f5-10-outbreak (The people whom an outbreak never reaches) {sim=outbreak}
The program `outbreak` follows a common infection through a town of 10,000 people, with the model of susceptible, infected and recovered. The numbers are made up and belong to no disease: $\beta = 0.5$ and $\gamma = 0.25$ for each day, so $R_0 = 2$. One person is infected at the start. The program writes the three groups to `sims/F5/outbreak/out/`. The peak comes on day 36, with 1,535 people infected at once. At that time 5,008 people are still susceptible, close to $N/R_0$, and the infected group begins to shrink. Before the outbreak is over, 2,976 more people get the infection. In the end 79.68 percent have had it, as the equation $z = 1 - e^{-R_0 z}$ says, and 2,032 people never get it.

*What it leaves out.* Any two people meet with the same chance. A real town has homes and schools, and people stay at home when they are ill. There is no chance in the model either. In a real town, an outbreak that starts with one person often ends by luck.

*What to change.* In the folder `sims`, run `go run ./F5/outbreak -immune 0.3`. When 30 percent of the people are immune from the start, 35.8 percent are infected, and the peak falls to 318 people. Then run it with `-immune 0.6`. Before you look, use $R_0$ to say if the infected group can grow at all.
:::

The final size depends on $R_0$ only, not on $\beta$ and $\gamma$ one by one: a slow disease and a fast one with the same $R_0$ reach the same share. The result also reaches further than its derivation. It holds when the illness has a silent first stage, or when some people are ill for longer than others. It fails for some kinds of uneven mixing [@ma2006].

::: check chk:f5-10-why-left
A friend says, "The 200 people who were not ill must have had better bodies." What does the model say?
:::
