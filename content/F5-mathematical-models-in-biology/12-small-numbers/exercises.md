---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Say first what is counted, and what makes it go up or down by one. A pocket calculator is enough for all problems but the last one.

::: exercise exr:f5-12-one-row {level=1 kind=computation}
A gene makes 0.6 messages in one minute, and each message has a chance of 0.2 in one minute to be broken up. A cell holds 5 messages now.

1. What is the mean number at rest?
2. What is the total rate of steps now?
3. What is the chance that the next step is a step up?
4. How long is the mean wait for the next step?
:::

::: exercise exr:f5-12-empty-cells {level=1 kind=computation}
A repressor protein sits in a cell in 3 copies on average, and its count follows the Poisson distribution.

1. Which share of the cells holds no copy?
2. Which share holds exactly 3?
3. How many cells without a copy do you expect in a colony of 1,000,000 cells?
4. What does this say about the sentence "the gene is off in this strain"?
:::

::: exercise exr:f5-12-read-the-dots {level=1 kind=data}
Look at @fig:f5-12-yeast-messages.

1. Which group of genes agrees with the dashed line?
2. For *GAL7* the mean was 10.6 and the standard deviation 9.9 [@gandhi2011]. Work out the variance and the ratio.
3. Which standard deviation would you expect for a mean of 10.6 if the messages came one at a time?
:::

::: exercise exr:f5-12-which-model {level=1 kind=context}
Say for each case whether you would use a smooth equation or steps by chance, and give one reason.

1. The sugar in a cup of tea that goes into solution.
2. The last 7 animals of a rare species.
3. A virus in the first week after one infected traveller arrives in a town.
4. The same virus when 20,000 people are infected.
:::

::: exercise exr:f5-12-same-steps {level=1 kind=context}
A person runs the method of Gillespie twice with the same rates and gets two different histories. The person says, "The program is broken." What do you answer? How could the person test the program?
:::

::: exercise exr:f5-12-play-three-rounds {level=2 kind=computation}
A flock has 2 females, with the birth rate $b = 0.3$ and the death rate $d = 0.2$ in one year for each. Play three rounds of the method of Gillespie. The random numbers for the waits are 0.50, 0.20 and 0.80. Those for the steps are 0.90, 0.10 and 0.70, and a number below the share of births gives a birth.

1. Make the table, with the total rate, the wait, the time and the step.
2. What is the share of births, and why is it the same in each row?
3. At which count does the total rate become zero, and what does the method do then?
:::

::: exercise exr:f5-12-founders-needed {level=2 kind=computation}
A project will bring females of a rare bird to an island. The expected rates are $b = 0.30$ and $d = 0.20$ in one year for each female.

1. What is the chance that the line of one female dies out?
2. How many females are needed to bring the chance of losing the flock below 1 in 100?
3. How many are needed if $d$ is 0.28?
4. Which danger is missing in your answers?
:::

::: exercise exr:f5-12-balance-of-noise {level=2 kind=data}
In strain RP22 of @sec:two-colours-in-one-cell the own part of the noise was 0.25 and the shared part 0.33 with the repressor at work. With the repressor taken off they were 0.063 and 0.098 [@elowitz2002].

1. Work out the total noise in both states.
2. Which share of the squared total is the own part, in both states?
3. The protein grew by a factor of about 33. If the own part fell as one over the root of the count, which value would you expect from 0.25? Give one reason for the gap to 0.063.
:::

::: exercise exr:f5-12-wait-and-see {level=2 kind=derivation}
In a population births and deaths have the same rate $b$ for each individual. Let $q(t)$ be the chance that the line of one individual is gone by the time $t$.

1. Show that $dq/dt = b\,(1 - q)^2$.
2. Check that $q = b t/(1 + b t)$ solves this equation and starts at 0.
3. With $b = 0.25$ in one year, how large is the chance after 4, after 20 and after 100 years?
4. What happens after a long time, and what does the mean do in the meantime?
:::

::: exercise exr:f5-12-judge-the-headline {level=2 kind=context}
A made-up newspaper writes, "Small schools are best." Nine of the ten schools with the highest marks are small. A reader finds that eight of the ten schools with the *lowest* marks are small as well.

1. Explain both lists with the rule for the relative spread.
2. How would you test whether small schools have a real advantage?
3. Where in this chapter is the same mistake close at hand?
:::

::: exercise exr:f5-12-design-two-colours {level=2 kind=context}
You think that the cells of a tomato leaf differ in how much they read one gene. You can put genes for two colours into tomato plants.

1. Design the experiment. What do you put behind which promoter, and what do you measure in each cell?
2. What will the dots look like if the leaf cells differ in size only?
3. How do you find out how much of the width of the cloud comes from the camera?
:::

::: exercise exr:f5-12-samples-and-cultures {level=2 kind=data}
A class counts pale seedlings. Table A has the counts from eight handfuls of one mixed bag of seeds: 4, 2, 5, 3, 6, 3, 5 and 4. Table B has the counts from eight plants, each with its own pod: 0, 0, 12, 0, 1, 0, 19 and 0. These are made-up numbers.

1. Work out the mean, the variance and the ratio for each table. Divide by 7 for the variance.
2. Which table looks like events one at a time?
3. Give an explanation for the other table that has to do with parents and their young.
:::

::: exercise exr:f5-12-bursts {level=3 kind=derivation}
A gene makes its messages in bursts. In a short time $dt$ a burst comes with chance $k\,dt$, and each burst makes $B$ messages at once. Each message is broken up by itself with the rate $g$.

1. Find the mean at rest from an equation for the mean.
2. Find an equation for the mean of $n^2$. When $n$ becomes $n + B$, the square grows by $2nB + B^2$. When $n$ becomes $n - 1$, it changes by $-2n + 1$.
3. Show that at rest the variance divided by the mean is $(B + 1)/2$. Test it for $B = 1$.
4. Which $B$ belongs to a mean of 40 and a variance of 1,600 [@raj2006]? Why is this only a rough guide?
:::

::: exercise exr:f5-12-upper-limit {level=3 kind=derivation}
A flock of females lives on an island with room for only 2. With 1 female there is a birth with the rate $b$ and a death with the rate $d$. With 2 females there are no births, and a death comes with the rate $2d$. Let $T_1$ and $T_2$ be the mean times until the flock is gone, from 1 and from 2 females.

1. Explain why $T_2 = 1/(2d) + T_1$.
2. Write the same kind of equation for $T_1$ and solve both.
3. With $b = 0.2845$ and $d = 0.2350$ in one year, how long does a flock of 1 last on average?
4. What has the limit changed? What do you expect for room for 100?
:::

::: exercise exr:f5-12-project-program {level=3 kind=data}
Write a program for the method of Gillespie, in any language that you know. Use the gene with $k = 0.4$ and $g = 0.1$ in one minute.

1. Start 1,000 cells with no message and follow each for 60 minutes. Make a bar graph of the counts at the end.
2. Compare it with the Poisson distribution for a mean of 4. Work out the mean, the variance and the share of empty cells.
3. Now let messages be lost faster when there are many of them: use the rate $g\,n/4$ for each message in the place of $g$. Does the variance still equal the mean?
4. Write three sentences that another person needs to repeat your run.
:::
