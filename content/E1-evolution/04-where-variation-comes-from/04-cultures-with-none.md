---
title: Cultures with none
---

In one of their experiments Luria and Delbrück raised 87 small cultures and tested the *whole* of each. In 29 of them not one cell was resistant. It is tempting to pass over a zero, because nothing is there to look at. Yet the zeros are the most useful counts of the experiment, and the reason is that a zero has only one history.

A count of 8 can mean eight late mutations, or one mutation three rounds before the end, or a mixture. You cannot tell from the count. A count of 0 means one thing: no mutation happened in that culture at all. So the share of zeros tells you about mutations, with no trouble from families.

Say it in words first. Suppose that a culture has a mean of one mutation. That does not mean that each culture has one. The mutations fall on the cultures by chance, so some cultures get two or three, and some get none. The share that gets none depends on the mean only. The larger the mean, the smaller that share.

Now find the share. Let $N$ be the number of cells and $m$ the mean number of mutations in a culture. Spread over $N$ cells, that is a chance of $m/N$ for each cell. Then one cell has *no* mutation with the chance $1 - m/N$. For a culture with none, all $N$ cells must be without one, so multiply the chance $N$ times.

::: proposition prop:e1-04-no-mutant (The share of cultures with no mutant)
Let each of $N$ cells mutate with the chance $m/N$, where $0 \le m \le N$, and let no cell affect another. Then the chance that the culture has no mutant is
$$ \left(1 - \frac{m}{N}\right)^{N}, $$
and this chance tends to $e^{-m}$ when $N$ grows and $m$ stays the same.
:::

::: proof
One cell stays without a mutation with the chance $1 - m/N$. No cell affects another, so the chance for all $N$ cells is the product of $N$ equal factors, which is $(1 - m/N)^N$. For the limit, take the logarithm: $N \ln(1 - m/N)$. For a small number $x$, $\ln(1 - x)$ is close to $-x$, and the error is of the size of $x^2$. Put $x = m/N$. The logarithm is then close to $-N \cdot m/N = -m$, with an error of the size of $m^2/N$, which tends to 0 when $N$ grows. So the chance tends to $e^{-m}$.
:::

::: lean prop:e1-04-no-mutant
:::

The number $e$ is about 2.718. Try the formula for $m = 1$. With 4 cells, $(3/4)^4 = 0.316$. With 100 cells, $(0.99)^{100} = 0.366$. In the limit, $e^{-1} = 0.368$. Real cultures have hundreds of millions of cells, so the limit is as good as exact. A culture with a mean of one mutation has no mutant in 37 cases of 100.

The proposition counts one chance for each cell. In a growing culture the chances belong to the divisions. To make $N$ cells from one cell takes $N - 1$ divisions, because each division adds one cell. For a large culture $N - 1$ and $N$ are the same for our purpose, so the formula holds for a growing culture too.

Read the formula the other way, and it becomes a measuring instrument. You count the share of zeros, and @fig:e1-04-zero-class gives you $m$.

::: figure fig:e1-04-zero-class {fig=e1-04-zero-class width=0.9 alt="A falling curve. The horizontal axis is the mean number of mutations in a culture, from 0 to 4. The upright axis is the share of cultures with no mutant, from 0 to 1. The curve starts at 1, passes 0.37 at a mean of 1, and falls close to 0.02 at a mean of 4. A dashed line goes from 0.33 on the upright axis across to the curve and then down to 1.10 on the horizontal axis, where a point in the accent colour marks 29 of 87 cultures."}
The share of cultures with no mutant falls as $e^{-m}$ when the mean number of mutations $m$ grows. Enter on the left with the share that you counted, go across to the curve, and read $m$ below. The experiment with 87 cultures had 29 with none, so $m$ is 1.10 [@luria1943].
:::

::: example ex:e1-04-read-m (Reading the mutation rate from the zeros)
In 29 of 87 cultures no cell was resistant, and each culture had about $2.4 \times 10^8$ cells. How often does the mutation occur?

The share with none is $29/87 = 0.333$. On the curve of @fig:e1-04-zero-class a share of 0.333 lies above 1.10. The formula gives the same: $m = -\ln(0.333) = 1.10$. So a culture had 1.10 mutations on average, and this small number was spread over $2.4 \times 10^8$ divisions:
$$ \frac{1.10}{2.4 \times 10^8} = 4.6 \times 10^{-9}. $$
At one division in about 200 million, a sensitive cell gave a resistant one. The paper counts per cell and per division cycle, which is a little different when the cells divide at different times, and it prints $3.2 \times 10^{-9}$.
:::

Notice what was done here. Nobody saw a mutation, and nobody saw a mutant before the test. From a count of *empty* plates came the rate of an event that happens once in some hundred million divisions. Methods of this family are still in use to measure a [[mutation-rate]] in bacteria, and Volume B3 turns them into a tool, the [[fluctuation-test>]].

The zeros also test the contact account once more. On that account every resistant cell is an event of its own, so $m$ would be the mean number of resistant cells. In the experiment with 87 cultures that mean was 28.6. The share of cultures with none would be $e^{-28.6}$, which is about 4 in ten million million. The experiment had 29 in 87.

## Do it in a machine

You can raise twenty thousand cultures in a second if they are made of numbers. The simulation of this chapter does that for both accounts, and @fig:e1-04-sim-spread shows its output.

::: simulation sim:e1-04-luria-delbruck (Two worlds with the same mean) {sim=luria-delbruck}
The program `luria-delbruck` grows cultures in two ways. In the growth world, a culture starts from one sensitive cell and doubles 27 times, to about 134 million cells. At each division there is a small chance that one of the two new cells is resistant, and the mean is one mutation per culture. In the contact world, no cell is resistant until the phage comes, and then each cell has the same small chance. The program sets that chance from the mean of the grown cultures, so the two worlds agree on the mean. Only the spread can tell them apart.

It checks the proposition. Of 20,000 simulated cultures in the growth world, a share of 0.3678 has no mutant, and $e^{-1} = 0.3679$. In the contact world the share is 0. The variance-to-mean ratio is 0.98 for contact and more than 20,000 for growth, where one culture had 65,536 resistant cells.

The program leaves out much. Its cells all divide at the same time. A resistant cell grows as fast as a sensitive one and never changes back, and each resistant cell is seen on the plate.

Change it. Set the mean number of mutations to 0.3 with `-m 0.3`, and predict the share of zeros before you run it. Then set `-doublings 10` and watch what happens to the largest family.
:::

::: figure fig:e1-04-sim-spread {fig=e1-04-sim-spread width=1 alt="Two bar charts of simulated cultures with the same upright scale, the share of cultures from 0 to 0.8. The horizontal axis is the number of resistant cells in classes that double in width: 0, 1, 2 to 3, 4 to 7, 8 to 15, 16 to 31, 32 to 63, 64 to 127, and 128 or more. The left chart, contact, has all its bars in the classes from 2 to 31, with the tallest at 8 to 15, and no bar at 0. The right chart, growth, has its tallest bar at 0, near 0.37, and then bars that shrink slowly to the right and reach the last class."}
Simulated counts for 20,000 cultures in each world, with the same mean of about 11 resistant cells. On contact, almost all cultures lie near the mean. With mutation during growth, more than a third have none, and a thin tail reaches far to the right. The classes double in width from left to right.
:::

Compare the simulated counts with the real ones of @fig:e1-04-real-counts. The real cultures look like the growth world: many zeros, some small counts, and a few far out. A simulation is no evidence about bacteria, because it does what you tell it. Its use is to show what each account *would* produce, so that you know what to look for.

::: check chk:e1-04-why-zero
Why does a culture with 0 resistant cells tell you more about the number of mutations than a culture with 8?
:::

::: check chk:e1-04-thirty-of-hundred
Of 100 cultures, 37 have no mutant. About how many mutations did a culture have on average? What would the number be if only 5 had none?
:::

::: check chk:e1-04-contact-zeros
In the contact world of the simulation, why does no culture have a count of 0, although resistance is rare there too?
:::
