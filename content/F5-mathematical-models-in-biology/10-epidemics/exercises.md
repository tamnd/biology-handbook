---
title: Exercises
---

One star means a short problem, and three stars mean a small project. A pocket calculator with $e^x$ and $\ln$ is enough. All towns, schools and diseases without a source are made up.

::: exercise exr:f5-10-read-boxes {level=1 kind=context}
Somebody draws four boxes in a row: $S$, $E$, $I$, $R$, with a solid arrow from each to the next. A dashed arrow with a plus sign runs from $I$ to the first solid arrow.

1. What could the box $E$ be?
2. Can a person in $E$ infect others in this drawing? How do you see it?
3. Write in words what the box $I$ gains and loses.
:::

::: exercise exr:f5-10-first-numbers {level=1 kind=computation}
In a town of 1,200 people a disease has $\beta = \qty{0.6}{d^{-1}}$ and $\gamma = \qty{0.2}{d^{-1}}$. Work out the mean time that a person is ill, $R_0$, the threshold, and the doubling time at the start.
:::

::: exercise exr:f5-10-one-step {level=1 kind=computation}
In the school of 1,000 with $\beta = \qty{0.5}{d^{-1}}$ and $\gamma = \qty{0.25}{d^{-1}}$ there are 800 susceptible, 120 ill and 80 recovered people. Take one step of a day. Then test your row with the sum.
:::

::: exercise exr:f5-10-true-false {level=1 kind=context}
True or false in the SIR model? Give a reason in one sentence.

1. At the peak nobody is susceptible any more.
2. At the peak as many people recover as fall ill.
3. When the outbreak is over, a new ill person can start it again at once.
4. If $R_0 = 0.9$, not a single person falls ill.
:::

::: exercise exr:f5-10-units-limit {level=2 kind=derivation}
1. Show with units that $\beta/\gamma$ is a pure number and that $1/\gamma$ is a time.
2. Put $S = N$ in the equation for $\mathrm{d}I/\mathrm{d}t$. Solve the equation that you get. For which $\gamma$ is it plain decay?
:::

::: exercise exr:f5-10-iterate {level=2 kind=computation}
Find the final size for $R_0 = 1.5$ to two decimals. Start from the guess 0.6 and do at least four steps. How many people of a town of 20,000 are left over?
:::

::: exercise exr:f5-10-r-from-size {level=2 kind=estimation}
After an outbreak of a new illness in a camp of 500 people, 200 had been ill. Nobody was immune before.

1. Work out $R_0$ from the share.
2. The camp doctor says, "So on average one ill person infected 1.28 others." Is that true for the whole outbreak?
:::

::: exercise exr:f5-10-school-start {level=2 kind=data}
In the school of 1978 there were 3 boys in bed on day 0 and 225 on day 4.

1. Work out the growth rate per day and the doubling time.
2. In the fit of @sec:a-good-fit-and-a-wrong-forecast, $\beta - \gamma$ is \qty{1.33}{d^{-1}}. Compare. Give one reason for the gap.
:::

::: exercise exr:f5-10-measles-years {level=2 kind=data}
The reported cases of measles in England and Wales, in thousands [@ukhsameasles]:

| 1950 | 1951 | 1952 | 1953 | 1954 | 1955 | 1956 | 1957 | 1958 | 1959 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 368 | 616 | 390 | 545 | 147 | 694 | 161 | 634 | 259 | 540 |

1. Work out the mean of the odd years and of the even years.
2. Which mean says more about the number of children born each year: one of these two, or the mean of all ten?
3. Suppose that nearly every child caught measles once, and that 700,000 were born per year. Roughly which share of the cases was reported?
:::

::: exercise exr:f5-10-half-speed {level=2 kind=computation}
In the school of 1,000 with ten ill people at the start, halve both rates: $\beta = \qty{0.25}{d^{-1}}$ and $\gamma = \qty{0.125}{d^{-1}}$. Predict without a new run: the day of the peak, the height of the peak, and the number never infected. The old values are day 17.5, 158 and 200.
:::

::: exercise exr:f5-10-design-blood {level=2 kind=context}
A third of a school was not ill in an outbreak. There are two explanations: (A) this third was immune before it began, (B) nobody was immune, and the disease spread weakly. A blood test can show whether a person has ever met this germ. Plan a study that tells A from B: whom do you test, when, and what does each explanation predict? Name one result that would speak against both.
:::

::: exercise exr:f5-10-judge-news {level=2 kind=context}
A newspaper writes about a made-up town: "The mathematicians forecast that 80 percent would fall ill. In the end it was 45 percent. Models are useless." The forecast took $R_0 = 2$ from the first week. In the second week the town closed its schools and cancelled its fair. Judge the claim in four or five sentences. What *would* show that the model is bad?
:::

::: exercise exr:f5-10-luck {level=3 kind=derivation}
One ill person arrives where everybody is susceptible. In a short time either of two things happens first: the person infects one other, with the chance $\beta/(\beta + \gamma)$, or recovers. Let $q$ be the chance that the outbreak that starts with one person dies out by luck.

1. Explain the equation
$$ q = \frac{\gamma}{\beta + \gamma} + \frac{\beta}{\beta + \gamma} q^2. $$
2. Solve it for $R_0$ above 1. What is $q$ for $R_0 = 2$?
3. Play it with a die or coins for $R_0 = 2$: 30 outbreaks, and stop each at 0 or at 20 ill people. Compare.
:::

::: exercise exr:f5-10-small-outbreaks {level=3 kind=derivation}
For a small $x$ the exponential is close to a short sum: $e^{-x} \approx 1 - x + x^2/2$. Use it in the equation of the final size to find a formula for $z$ when $R_0$ is a little above 1. Test it at $R_0 = 1.1$, where the exact value is 0.176, and at $R_0 = 2$. Where does it stop being useful, and why?
:::

::: exercise exr:f5-10-births {level=3 kind=derivation}
Give the model births: the number $b$ of children per day enters $S$, and the same number of people of all ages leaves the three boxes together, in proportion to their size. Find the level at which $I$ is above 0 and nothing changes any more. Show that $S$ at this level lies close to the old threshold when a life is much longer than the illness. What does this say about measles in a big country before the vaccine?
:::
