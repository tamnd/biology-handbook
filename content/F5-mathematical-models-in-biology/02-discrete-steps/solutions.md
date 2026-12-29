---
title: Solutions
---

## Are you ready?

::: answer chk:f5-02-ready
1. $100 \times 2 \times 2 \times 2 = 800$, a factor of $2^3 = 8$.
2. $160 - 8 + 30 = 182$. The gain is 22 of 160, so $22/160 = 0.14$, about 14 percent.
3. A state variable changes while the model runs, and you follow it. A parameter is a number that the model holds fixed during a run.
4. It is an assumption. Write it down, so that others can test it.
5. Its slope there: how steeply the graph rises or falls at that point.
:::

## Check yourself

::: answer chk:f5-02-next-year
$180 - 19 + 15 = 176$ cranes. Per head $b = 15/180 = 0.083$ and $d = 19/180 = 0.106$. More were lost than arrived, so the flock shrank.
:::

::: answer chk:f5-02-name-the-parts
The parameters are $b$ and $d$, and the state variable is $N$. The $t+1$ is a name tag: the count one step after $N_t$.
:::

::: answer chk:f5-02-which-lambda
$0.9^2 \times 100 = 81$, then 100, and $1.1^2 \times 100 = 121$.
:::

::: answer chk:f5-02-next-crowded-year
The free share is $1 - 0.392 = 0.608$. The plants added are $0.5 \times 392 \times 0.608 = 119$. Year 5 has $392 + 119 = 511$ plants.
:::

::: answer chk:f5-02-read-the-diagonal
On the diagonal next year has the same number as this year. Where the curve runs below it, next year has fewer plants, so the number falls.
:::

::: answer chk:f5-02-find-the-fixed-points
$N^* = 0.8 N^* + 30$ gives $0.2 N^* = 30$ and $N^* = 150$. At 150 birds the colony loses a fifth, 30 birds, and exactly 30 arrive.
:::

::: answer chk:f5-02-stable-or-not
The graph is a straight line with the slope 0.8. The size is below 1, so 150 is stable. The slope is above zero, so the walk is a staircase.
:::

::: answer chk:f5-02-gap-after-frost
The slope at $K$ is $2 - 2.2 = -0.2$. After one year the gap is about $-0.2 \times (-10) = +2$, and after two years about $-0.4$. The rule itself gives $+1.9$ and $-0.4$.
:::

::: answer chk:f5-02-chaos-or-chance
The two calculators round differently, or one student rounded a number on the way. A difference in the tenth digit is a second start, and chaos enlarges it.
:::

::: answer chk:f5-02-second-beetle-step
Pupae: $0.80 \times 37 = 30$. Adults: $3 \times e^{-0.35 \times 50} + 0.04 \times 50 = 2$. The 50 adults leave almost none of the pupae.
:::

::: answer chk:f5-02-why-hold-by-hand
The hand sets one parameter and leaves the rest as it is, so a difference between the jars comes from that parameter. Without it the rule would have been tested at one setting only.
:::

::: answer chk:f5-02-choose-the-step
Poppies: a year. Oaks: ten years, from count to count. Yeast is the poorest case, because the cells do not divide together.
:::

::: answer chk:f5-02-recall
1. A rule that gives the state after a step from the state before it. It also needs a first value.
2. The factor of one step: one, plus the young per head, less the losses per head.
3. $N_t = \lambda^t N_0$.
4. The growth per head falls in a straight line with the number of plants and is zero at $K$.
5. A number that the rule sends to itself. In the crowded rule 0 and $K$.
6. Pushes. The size 1.3 is above 1, and the sign below zero gives a spiral.
7. $2^{10} = 1024$, about a thousand times.
8. A statement that the model takes as true. Write it down so that others can test it.
:::

## Problems

::: solution exr:f5-02-crane-books
The adults of the next winter are the birds that came back. So $185 - 169 = 16$ were lost, and the new count is $169 + 25 = 194$. Per head, $b = 25/185$ and $d = 16/185$. As a check, $\lambda = 194/185$ too.
:::

::: answer exr:f5-02-crane-books
16 lost, 194 birds; $b = 0.135$, $d = 0.086$, $\lambda = 1.049$.
:::

::: solution exr:f5-02-geometric-by-hand
Multiply by 1.2 each time. Twice the start is 100, and the fourth year is the first above it. Check: $1.2^4 = 2.07$.
:::

::: answer exr:f5-02-geometric-by-hand
60, 72, 86.4, 103.7; in the fourth year.
:::

::: solution exr:f5-02-mean-factor
The factors are $22/18 = 1.222$, $26/22 = 1.182$ and $16/26 = 0.615$. Their ordinary mean is $3.019/3 = 1.006$, which says that the flock grew a little. But it shrank, from 18 to 16. Factors are multiplied, so ask for the $\lambda$ with $\lambda^3 = 16/18$. It is $(16/18)^{1/3} = 0.961$, the geometric mean.
:::

::: answer exr:f5-02-mean-factor
1.222, 1.182, 0.615; ordinary mean 1.006, false; geometric mean 0.961, true.
:::

::: solution exr:f5-02-read-the-web
(a) The counts climb or fall towards the fixed point and do not pass it. (b) They jump from side to side, further off each time. (c) They jump from side to side and come nearer. (d) They repeat two values. The box tells you nothing certain about the slope at the crossing.
:::

::: answer exr:f5-02-read-the-web
(a) slope between 0 and 1; (b) below $-1$; (c) between $-1$ and 0; (d) a cycle of two years, slope not known.
:::

::: solution exr:f5-02-too-many
Year 1: $1400 + 0.5 \times 1400 \times (1 - 1.4) = 1400 - 280 = 1120$. Year 2: $1120 + 0.5 \times 1120 \times (-0.12) = 1052.8$. Year 3: $1052.8 - 0.5 \times 1052.8 \times 0.0528 = 1025.0$. The slope at $K$ is $+0.5$, so near $K$ the walk stays on its side.
:::

::: answer exr:f5-02-too-many
1,120, then 1,053, then 1,025. No.
:::

::: solution exr:f5-02-hidden-assumptions
$1.1^{25} = 10.83$, and $40 \times 10.83 = 433$, so the sum is right. It assumes that one year stands for all years, that the crowd costs nothing up to ten times the number, and that no storks came from another town. Check first whether the 40 pairs grew by their own young: ring the young and count which of the new pairs were born here.
:::

::: answer exr:f5-02-hidden-assumptions
433 pairs; a fixed factor, no crowding, nobody from outside.
:::

::: solution exr:f5-02-colony-with-guests
$N^* = a N^* + c$ gives $N^* = c/(1 - a)$. Take the equation of the fixed point away from the rule: $N_{t+1} - N^* = a N_t + c - a N^* - c = a (N_t - N^*)$. This holds from any start. For $a = 0.8$ the gap after $t$ years is $100 \times 0.8^t$. After 10 years it is 10.7, after 11 years 8.6.
:::

::: answer exr:f5-02-colony-with-guests
$N^* = c/(1-a)$; 11 years.
:::

::: solution exr:f5-02-largest-gain
Write the gain as $(\lambda - 1)(N - N^2/K)$. Its derivative is $(\lambda - 1)(1 - 2N/K)$, which is zero at $N = K/2$. It falls through zero there, so this is the top. The gain there is $(\lambda - 1) \times \frac{K}{2} \times \frac12 = (\lambda - 1) K/4$. For the meadow: at 500 plants, $0.5 \times 1000/4 = 125$.
:::

::: answer exr:f5-02-largest-gain
At $N = K/2$; the gain is $(\lambda - 1) K/4$, here 125 plants.
:::

::: solution exr:f5-02-harvest
The rule is $f(N) = N + 0.5 N (1 - N/1000) - 80$. At a fixed point $0.5 N (1 - N/1000) = 80$, so $N^2 - 1000 N + 160\,000 = 0$, and $N = 500 \pm 300$: 200 and 800. The slope is $f'(N) = 1.5 - N/1000$. It is 1.3 at 200, unstable, and 0.7 at 800, stable. From 150 plants the walk goes down: 134, 112, 81, 39, and then the meadow is empty. If 130 are taken, there is no fixed point, because the largest gain is 125. The meadow is lost from each start.
:::

::: answer exr:f5-02-harvest
200, unstable (slope 1.3), and 800, stable (slope 0.7). From 150 it dies out; with 130 taken it dies out from each start.
:::

::: solution exr:f5-02-ricker-slope
By the product rule $f'(N) = \lambda^{1 - N/K} - N \frac{\ln \lambda}{K} \lambda^{1 - N/K}$. At $N = K$ the power is $\lambda^0 = 1$, so $f'(K) = 1 - \ln \lambda$. The size is below 1 for $0 < \ln \lambda < 2$, so for $1 < \lambda < e^2 = 7.39$. The crowded rule allows only $\lambda < 3$. The place of the border depends on the form of the crowd effect.
:::

::: answer exr:f5-02-ricker-slope
Stable for $1 < \lambda < 7.39$.
:::

::: solution exr:f5-02-doubling-cranes
194 is twice 97, so $\lambda^{18} = 2$ and $\lambda = 2^{1/18} = 1.039$. From 2003 to 2025 are 22 years: $194 \times 2^{22/18} = 453$ birds. That is below the interval of the survey. In the cranes: the chances of loss and of young can change. In the counting: the survey adds an estimate of birds that nobody saw.
:::

::: answer exr:f5-02-doubling-cranes
1.039; 453 birds, below the interval.
:::

::: solution exr:f5-02-forecast-years
Ask for the $t$ with $1.6^t = 100$: $t = \ln 100 / \ln 1.6 = 9.8$, about 10 years. An error of 0.01 must grow by 10,000: $t = \ln 10\,000 / \ln 1.6 = 19.6$. So a hundred times better counting wins about 10 years. For $\lambda = 1.5$ the error shrinks by itself.
:::

::: answer exr:f5-02-forecast-years
About 10 years; about 10 more; nothing in the long run.
:::

::: solution exr:f5-02-test-the-cycle
The crowd: thinned plots have fewer flowering plants this year, those have more room, and next year such a plot has more plants than its neighbours. The rain: thinned and full plots both follow the weather. Plan: 20 plots, ten thinned and ten left as they are, chosen by lot. Count the flowering plants of each plot each year for at least four years. The idea of the crowd is refuted if thinned and full plots go up and down together, with no difference in the year after thinning.
:::

::: answer exr:f5-02-test-the-cycle
Thinning shifts the cycle only if the crowd makes it. The control is plots that are not thinned.
:::

::: hint exr:f5-02-two-year-values
For part 2, take one equation away from the other and divide by $p - q$, which is not zero. Then add the two equations and use $p^2 + q^2 = (p+q)^2 - 2pq$. For part 3, $p$ and $q$ are the roots of $x^2 - (p+q) x + pq = 0$; look at what stands under the root.
:::

::: answer exr:f5-02-two-year-values
Real and different for $(\lambda + 1)(\lambda - 3) > 0$, so for $\lambda > 3$. For 3.3: $x = 0.479$ and $0.824$, which are 688 and 1,182 plants.
:::

::: hint exr:f5-02-draw-the-route
Put $\lambda$ in the first row and let each column be one run. Near the borders 200 years may be too short; make the run longer and see whether the picture changes.
:::

::: answer exr:f5-02-draw-the-route
One branch up to 3, two up to about 3.45, then four, eight and a cloud from about 3.57, with narrow gaps in it.
:::
