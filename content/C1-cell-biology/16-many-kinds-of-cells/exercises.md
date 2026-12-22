---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living body?

::: exercise exr:friend-stem-cells {level=1 kind=context}
A friend says: "A stem cell can turn into any kind of cell in your body." Answer in three sentences. Say what is true of this, name the one kind of stem cell for which it holds, and name a stem cell for which it does not.
:::

::: exercise exr:same-genes {level=1 kind=context}
In one sentence each, answer a classmate who asks: "If my nerve cells and my skin cells came from the same egg and hold the same DNA, why are they not the same?" Then say what single experiment you would point to as proof that they do hold the same DNA.
:::

::: exercise exr:rank-potency {level=1 kind=context}
Put these in order of potency, widest first, and name the grade of each: a blood stem cell, a fertilised egg, a cell from the inside of an early embryo, a stem cell of the skin that makes only skin cells.
:::

::: exercise exr:doublings {level=1 kind=computation}
A committed blood cell divides once a day and doubles each time.

1. After how many days is one such cell more than 1,000 cells?
2. After how many days is it more than a million?
3. What does this say about how a stem cell that divides only once a year can keep a factory of millions running?
:::

::: exercise exr:per-year {level=1 kind=data}
Open the data set `blood-lineage`, or use @fig:c1-16-division-rate.

1. Turn each time between divisions into divisions per year, by dividing 52 by the number of weeks.
2. Write the four animals in order, most divisions per year first.
3. In one sentence, say how the rate goes with the size and lifespan of the animal.
:::

::: exercise exr:red-cells {level=2 kind=estimation}
The body replaces about \qty{3.3e11}{} cells a day, and about nine in ten are blood cells [@sender2021]. A body holds about \qty{3.0e13}{} cells, of which about 84 percent are red blood cells [@sender2016].

1. How many blood cells does the body make each second?
2. Work out how many red blood cells the body holds. Then, taking all the replaced blood cells as red cells and the red cell number as steady, estimate how long a red blood cell lasts, in days.
3. Name one reason your estimate of the lifetime is only rough.
:::

::: exercise exr:renewal-pool {level=2 kind=derivation}
Use @prop:renewal-balance. A reserve starts with $N_0$ stem cells. Each round, every stem cell divides, and each daughter stays a stem cell with chance $p$.

1. Write the mean number of stem cells after one round, after two rounds and after $k$ rounds.
2. For $p = 0.5$, $p = 0.6$ and $p = 0.4$, say what happens to the reserve over many rounds.
3. The body holds $p$ close to $0.5$. Which part of @sec:stem-cells explains how it does so, without a cell counting anything?
:::

::: exercise exr:amplify-steps {level=2 kind=computation}
A blood stem cell sends off one committed daughter. That daughter and its children divide every day, doubling each time, for 12 days, and then all stop and mature.

1. How many mature cells come from the one committed daughter?
2. If the stem cell sends off one such daughter each day, roughly how many mature cells does it yield each day once the pipeline is full?
3. Why does the body use this plan, a slow root and fast daughters, rather than a fast stem cell?
:::

::: exercise exr:niche-test {level=2 kind=context}
You think a tissue stem cell stays a stem cell only because of signals from its niche. Plan an experiment to test this. Say what you would do to the stem cell or its niche, what you would measure, what result would support your idea, and what result would make you give it up.
:::

::: exercise exr:pool-drift {level=2 kind=data}
@fig:c1-16-exr-pool shows the size of a stem cell reserve over 20 rounds of division, for three made-up values of $p$.

1. Which line has $p$ above one half, which below, and which at one half? Say how you can tell.
2. One line wanders up and down but does not race away or die. Why can a reserve at $p = 0.5$ still wander, even though its mean stays the same?
3. From the figure, which value of $p$ would empty the marrow of stem cells first?
:::

::: figure fig:c1-16-exr-pool {fig=c1-16-exr-pool width=0.65 alt="A graph with rounds of division from 0 to 20 across, and the number of stem cells from 0 to 300 up. Three lines start together at 100. One rises steadily to about 280. One falls to near 0 by round 18. One wanders around 100 without a clear trend."}
The size of a stem cell reserve over 20 rounds, for three values of $p$, from made-up numbers for @exr:pool-drift.
:::

::: exercise exr:why-slow {level=2 kind=context}
A blood stem cell divides about once a year, far more slowly than its committed daughters. Give two reasons from the chapter why a body might keep its stem cells dividing slowly. For one of them, say which chapter of this volume explains the danger that fast division brings.
:::

::: exercise exr:lifetime {level=3 kind=data}
Open `blood-lineage`. A mouse lives about 3 years and a human about 80.

1. Work out the number of blood stem cell divisions in a whole life for the mouse and for the human.
2. Compare the two. Are they closer than the yearly rates are? The paper suggests the lifetime number is about the same across mammals. Does your result fit?
3. The table has only four animals, and every value comes from a model. Say what you would need to measure, and in how many species, to test the suggestion properly.
:::

::: exercise exr:ips-check {level=3 kind=context}
A laboratory makes induced pluripotent stem cells from a person's skin cell (@ev:ips) and claims they match embryonic stem cells. Plan the tests you would ask for before you believe the claim. Say what "pluripotent" means in terms of what the cells can make, how you would test it, and one way an induced cell might still differ from an embryonic one.
:::

::: exercise exr:one-way-street {level=3 kind=context}
Before 2006 many biologists held that differentiation was a one-way street. Two findings had already cast doubt: Gurdon's frog in 1962 (@ev:gurdon) and the plant cuttings that anyone can grow (@lab:cutting). Explain why each finding is hard to square with a strict one-way street, and why the induced stem cells of @sec:making-a-stem-cell settled the matter. Say what all three have in common about where a cell stores its kind.
:::
