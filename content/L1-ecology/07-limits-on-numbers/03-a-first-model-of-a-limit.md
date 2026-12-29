---
title: A first model of a limit
---

Five snails crawl over the wall of a small pond. Its stones are green with algae, and no other snail has found it yet. What will the number of snails do? We count births, count deaths, and ask how each depends on the crowd. The numbers in this section are made up and round, so that you can follow with a pencil.

Suppose that a snail has 1.5 young per year on average, crowded or not. In an almost empty pond the chance to die gives 0.5 deaths per snail and year. Each snail in the pond adds 0.01 to this number, because there is less to eat. Write the births and the deaths per snail for ponds with different crowds.

| Snails in the pond | Births per snail and year | Deaths per snail and year | Growth per snail and year | Growth of the pond, snails per year |
| --- | --- | --- | --- | --- |
| 5 | 1.5 | 0.55 | 0.95 | 4.75 |
| 25 | 1.5 | 0.75 | 0.75 | 18.75 |
| 50 | 1.5 | 1.00 | 0.50 | 25 |
| 75 | 1.5 | 1.25 | 0.25 | 18.75 |
| 100 | 1.5 | 1.50 | 0 | 0 |
| 120 | 1.5 | 1.70 | $-0.20$ | $-24$ |

Fill in the last two columns yourself. The fourth is births minus deaths. The fifth is the fourth times the number of snails.

The growth per snail falls in even steps. But the growth of the pond goes up first and then down. With 5 snails each one does well, but there are only five of them. With 100 snails each one only replaces itself. At 50 the pond gains most, and that answers the second question of your prediction.

## From the table to a formula

Now the same in letters. Let $N$ be the number of snails and $t$ the time in years. Each snail has $b$ young in a year, here 1.5. In an empty pond each snail has the death rate $d$, here 0.5. The difference $r = b - d$ is the growth rate per head in an empty pond, here 1 per year. With more snails the growth per head falls along a straight line, and it reaches 0 at the number $K$, here 100. A line that starts at $r$ and reaches 0 at $K$ is $r(1 - N/K)$. Check it with the table: for $N = 25$ it gives $1 \times (1 - 0.25) = 0.75$.

The growth of the whole pond is the growth per head times the number of heads. Biologists write $\frac{dN}{dt}$ for it: the number of snails that the pond gains per year at this moment.

::: model mod:l1-07-logistic (Growth with a limit) {lean="none: a model of births and deaths in a pond, whose assumptions are about animals and not about numbers"}
*Assumptions.* No snail enters the pond and none leaves. All snails are alike. The growth per head falls along a straight line as the number rises, and it answers to the crowd of this moment, without delay. The conditions do not change, and chance plays no part. The numbers $r$ and $K$ are above 0.

*Result.* The number of snails changes at the rate
$$ \frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right). $$ {#eq:l1-07-logistic}

*Where it fails.* In small populations, where chance rules. Where the weather or an enemy changes the conditions. Where the crowd of last year counts, and not that of today.
:::

This is the model of [[logistic-growth>]]. Pierre-François Verhulst published it in 1838 [@verhulst1838], and Volume L2 studies it in full. The number $K$ is called the [[carrying-capacity>]]. In the model it is the number at which births and deaths are equal. It is not the largest number that can ever be in the pond. Put 120 snails in: the growth is $-24$ snails per year, and the number falls.

Check the two ends of the formula. When $N$ is small, $N/K$ is almost 0, the bracket is almost 1, and the equation becomes $\frac{dN}{dt} = rN$. That is the growth without a limit of Chapter 6. When $N = K$, the bracket is 0 and nothing changes. @fig:l1-07-logistic draws three views of the pond.

::: figure fig:l1-07-logistic {fig=l1-07-logistic width=1 alt="Three graphs. Panel a, per snail, against the number of snails from 0 to 120: births are a level line at 1.5 and deaths a rising line from 0.5; they cross at 100 snails. Panel b, whole pond: the growth is a hump with its top of 25 snails per year at 50 snails, and it is 0 at 100 snails. Panel c, in time: the number climbs from 5 in a curve like an S, passes 50 after about 3 years and bends towards a dashed line at 100."}
One pond in three views, for the made-up numbers of the text. (a) Births and deaths per snail and year. The lines cross at 100 snails. (b) Growth of the whole pond, in snails per year. It is greatest at half of the limit. (c) The number of snails in time. The curve is steepest where the hump in (b) is highest. The curves are calculated and not measured.
:::

::: proposition prop:l1-07-fastest-at-half (Fastest growth at half the limit)
Let $r$ and $K$ be above 0. In the model of @eq:l1-07-logistic the growth $rN(1 - N/K)$ is never above $rK/4$, for any number $N$. It is equal to $rK/4$ exactly when $N = K/2$.
:::

::: proof
Measure how far $N$ lies from the half, and write $N = K/2 + x$. The number $x$ is positive above the half and negative below it. Then $1 - N/K = 1/2 - x/K$, and
$$ rN\left(1 - \frac{N}{K}\right) = \frac{r}{K}\left(\frac{K}{2} + x\right)\left(\frac{K}{2} - x\right) = \frac{r}{K}\left(\frac{K^2}{4} - x^2\right) = \frac{rK}{4} - \frac{r x^2}{K}. $$
The last term takes away $r x^2/K$. This is never negative, because $r$ and $K$ are above 0 and $x^2$ is a square. So the growth is never above $rK/4$. It reaches this value only when $x = 0$, and that is $N = K/2$.
:::

For the pond, $rK/4 = 1 \times 100/4 = 25$ snails per year at 50 snails, as in the table.

## Does the pond ever fill?

To get the number itself you could go forward in steps of a year: 5 snails gain $5 \times 0.95 = 4.8$ in the first year, and so on. Such steps are coarse, because snails born in January have young before December. For steps as small as you like there is a formula, and we can prove what it does in the long run.

::: proposition prop:l1-07-tends-to-limit (The number tends to the limit)
Let $r$, $K$ and the number at the start $N_0$ be above 0. Then
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-rt}} $$ {#eq:l1-07-solution}
starts at $N_0$, follows @eq:l1-07-logistic at each time $t \ge 0$, and tends to $K$ as time goes on. So each population of the model that starts above 0 tends to $K$.
:::

::: proof
Write $A = (K - N_0)/N_0$ and $D = 1 + A e^{-rt}$, so that $N = K/D$.

*The start.* At $t = 0$ we have $e^0 = 1$ and $D = 1 + A = K/N_0$. So $N = K/D = N_0$.

*The size of $D$.* If $N_0 \le K$, then $A \ge 0$ and $D \ge 1$. If $N_0 > K$, then $A$ lies between $-1$ and 0. Since $e^{-rt}$ is at most 1, $D$ is at least $1 + A$, which is above 0. So we never divide by 0.

*The equation.* The rate of change of $D$ is $-rAe^{-rt} = -r(D - 1)$. The rate of change of $K/D$ is $-K/D^2$ times the rate of change of $D$, so
$$ \frac{dN}{dt} = \frac{K}{D^2}\, r(D - 1) = r\,\frac{K}{D}\left(1 - \frac{1}{D}\right) = rN\left(1 - \frac{N}{K}\right), $$
because $1/D = N/K$.

*The long run.* As $t$ grows, $e^{-rt}$ tends to 0, so $D$ tends to 1 and $N = K/D$ tends to $K$. Starting from $N_0$, the equation has only one solution, a fact that Volume F5 explains, so there is no other curve to worry about.
:::

::: example ex:l1-07-pond-time (When is the pond half full?)
*Step 1.* With $N_0 = 5$ and $K = 100$ we have $(K - N_0)/N_0 = 95/5 = 19$, so $N(t) = 100/(1 + 19 e^{-rt})$, where $r$ is 1 per year.

*Step 2.* The pond holds 50 snails when $19 e^{-rt} = 1$. This gives $rt = \ln 19 = 2.94$, so $t$ is 2.94 years.

*Step 3.* After 8 years there are $100/(1 + 19 \times 0.000335) = 99$ snails.

*Conclusion.* The pond is half full after about 3 years and almost full after 8.
:::

Which of the assumptions do you trust least? Real snails are born, grow and age, and real ponds freeze. And chance is not small when there are five snails: with a chance to die of more than a third in a year, all five could be gone before the first eggs hatch. A box with a proof checks the model and not the ponds.

::: simulation sim:l1-07-crowd (One thousand ponds with one limit) {sim=crowd}
The program `crowd` puts 5 snails into each of 1,000 ponds that are all alike. All the numbers are made up. Each snail gives 1.5 young a year. The rate of death is 0.5 a year in an empty pond, and it grows with crowding until it equals the births at $K = 100$ snails. On average a pond then gains $rN(1 - N/K)$ snails a year, with $r = 1$. Chance decides the time of each birth and each death. The program writes the ponds to `sims/L1/crowd/out/`. It also measures the growth at each number, as a field worker would. The growth is fastest at 49.6 snails, with 25.0 snails a year. The equation says 25 at $K/2 = 50$. After 20 years the mean is 97.1 snails, with a standard deviation of 14.3. In 6 of the ponds there is no snail left.

*What it leaves out.* There are no seasons, and a young snail can have young at once. Crowding acts at once and through deaths only. No snail comes from another pond, so an empty pond stays empty. Food, enemies and weather are all inside the one number $K$.

*What to change.* In the folder `sims`, run `go run ./L1/crowd -k 10`. The equation still ends at its limit of 10 snails, but 272 of the 1,000 ponds are empty after 20 years. Then run it with `-birth 5.5 -death 4.5`. The growth $r$ and the limit $K$ are the same as at first. Before you look, say if as few ponds are empty as at first.
:::

::: check chk:l1-07-new-pond
A larger pond has $r = 1$ per year and $K = 400$ snails. At which number does it gain the most snails per year, and how many is that?
:::
