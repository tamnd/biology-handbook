---
title: The method of Gillespie
---

In the 1970s Daniel Gillespie asked how to follow the molecules in a small drop one by one, when the equations know only smooth amounts. The full answer appeared in 1977, and it needs two random numbers for each step [@gillespie1977].

You could take the table of @sec:chance-steps-of-a-count and throw dice for each small time $dt$: up, down or nothing. With $dt = 0.1$ minutes nothing happens in 92 of 100 throws. That is slow, and a little wrong as well, because two steps can fall into the same $dt$. Gillespie asked two other questions. *When* is the next step? And *which* step is it?

## When is the next step?

Add up the rates of all steps that are possible now. For our count they are $k$ up and $g\,n$ down, so

$$ a = k + g\,n $$ {#eq:f5-12-total-rate}

is the rate at which anything happens.

What is the chance that nothing happens for a longer time $w$? Cut the time into many short pieces. Nothing must happen in any of them, so multiply the chances. The chance to be still waiting falls by the same share in each piece. That is [[exponential-decay]], and the chance to wait longer than $w$ is $e^{-a w}$.

Now turn it around. Take a random number $u$ between 0 and 1, all values equally likely, and ask which waiting time has this chance:

$$ u = e^{-a w}, \qquad w = \frac{-\ln u}{a} . $$ {#eq:f5-12-wait}

::: derivation der:f5-12-wait (The formula gives the right waiting times) {lean="none: a short argument about one random number, written out here"}
The time $w$ that comes out is longer than a time $t$ when $-\ln u > a\,t$. That is the same as $u < e^{-a t}$. Since all values of $u$ between 0 and 1 are equally likely, the chance that $u$ is below $e^{-a t}$ is $e^{-a t}$ itself. This is the chance of no step in the time $t$, as it must be.
:::

Test it. A $u$ near 1 gives a wait near 0, and a $u$ near 0 gives a long wait. The mean wait is $1/a$, so with many molecules the waits are short.

## Which step is it?

Each step gets the share that its rate has in the total. A step up has the share $k/a$, and a step down has the share $g\,n/a$. Take a second random number $u$. If it is below $k/a$, go up. If not, go down. @fig:f5-12-gillespie-strip shows the two questions as a clock and a ruler.

::: figure fig:f5-12-gillespie-strip {fig=f5-12-gillespie-strip width=1 alt="Four panels. 1, add the rates: five wavy threads, 0.4 up, 0.5 down, 0.9 in all. 2, when: a clock, wait 0.32 minutes. 3, which: a ruler from 0 to 1, divided at 0.44 into up and down, with a mark at 0.62 in the part marked down. 4, do the step: four wavy threads and one that is broken into pieces."}
One round of the method, the second row of the table below. (1) Five messages give a total rate of 0.9 in one minute. (2) The first random number sets the wait. (3) The second picks the step. (4) Four messages are left.
:::

::: algorithm alg:f5-12-gillespie (The Gillespie algorithm for one count)
Start with the time $t = 0$ and a count $n$.

1. Work out the rate of each possible step and add them: $a = k + g\,n$. If $a = 0$, stop, because nothing can happen any more.
2. Take a random number $u$ and set the wait $w = -\ln u / a$. Move the time forward by $w$.
3. Take a new random number $u$. If $u < k/a$, set $n$ to $n + 1$. If not, set $n$ to $n - 1$.
4. Write down the time and the count, and go back to step 1.
:::

This is the **Gillespie algorithm**. Gillespie wrote that it "never approximates infinitesimal time increments" by finite steps of time [@gillespie1977]. Each run is one possible history, drawn with the chances of the model. With more kinds of steps the ruler gets more parts.

## Four rounds by hand

Take the gene of the last section, with $k = 0.4$ and $g = 0.1$ in one minute, and start with 4 messages. The random numbers in this table are made up. Do the first row with a calculator.

| Messages | Total rate | First number | Wait (min) | Time (min) | Share up | Second number | Step |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0.8 | 0.37 | 1.24 | 1.24 | 0.50 | 0.21 | up to 5 |
| 5 | 0.9 | 0.75 | 0.32 | 1.56 | 0.44 | 0.62 | down to 4 |
| 4 | 0.8 | 0.12 | 2.65 | 4.21 | 0.50 | 0.85 | down to 3 |
| 3 | 0.7 | 0.56 | 0.83 | 5.04 | 0.57 | 0.43 | up to 4 |

::: example ex:f5-12-third-round (The third round in full)
The total rate is $0.4 + 0.1 \times 4 = 0.8$ in one minute, and the wait is $-\ln 0.12/0.8 = 2.65$ minutes. The clock goes from 1.56 to 4.21 minutes. The share of a step up is $0.4/0.8 = 0.5$. The second number, 0.85, is not below 0.5, so a message is lost and 3 are left.
:::

Your own numbers will give another history, and no history is the true one. But if a computer plays 10,000 cells for an hour, the shares of the counts must come near the hill of @fig:f5-12-hill-at-rest for $m = 4$. This is a good test of a program, because here we know the answer.

::: check chk:f5-12-zero-rate
A count has $k = 0$ and starts at $n = 3$. Follow the method in words. How does the run end, and where does step 1 notice it?
:::

::: simulation sim:f5-12-birthdeath (Ten thousand cells with one rule) {sim=birthdeath}
The program `birthdeath` makes and loses molecules one at a time in 10,000 cells that are all alike. A cell makes a molecule at the rate $k = 1$ each minute, and each molecule is lost at the rate $g = 0.1$ for each minute. Both numbers are made up. Chance decides the time of each event, and one seed gives one result. The program writes the cells to `sims/F5/birthdeath/out/`, with the first 20 events of one cell in `events.csv`. After 100 minutes the mean is 9.97 molecules, and $k/g$ is 10. The variance is 9.77, close to 10 too. The cells have the same rates and the same start, but one cell has 0 molecules and another has 24. The spread is 31 percent of the mean.

*What it leaves out.* Many real genes work in bursts, and then the variance is larger than the mean. Real cells also grow, divide and share their molecules. Here no molecule changes the rate at which new ones are made.

*What to change.* In the folder `sims`, run `go run ./F5/birthdeath -k 100 -cells 1000`. The mean is now 999 molecules, and the spread is 3 percent of it. Then run it with `-k 10 -g 1 -minutes 10`, so that both rates are ten times as large. Before you look, say what happens to the mean and to the variance.
:::

## When is chance worth the trouble?

The method is exact and slow, because it takes each step by itself. For a million copies of a protein the relative spread is $1/\sqrt{10^6} = 0.001$, and the smooth equation is good enough. So count first. With thousands or more, use the equation. With tens, use chance. And use chance whenever zero matters, because a smooth amount can sink to 0.3 of an animal and climb up again. An animal cannot.
