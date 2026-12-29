---
title: Cranes counted each winter
---

Think of the winter of 1996 at Aransas. The count is 160 cranes. In spring they fly north and nest, usually with two eggs. In autumn the flock comes back. Some birds are missing. Beside other pairs walks a young bird the colour of cinnamon, so that you can tell it from the white adults [@cwsfws2005].

In 1997 there were 152 adults and 30 young. All 152 were in the flock of the winter before. So of 160 birds, 8 were missing. You can do the books:

$$ 160 - 8 + 30 = 182. $$

In words: the birds of the next winter are the birds of this winter, less the lost, plus the young.

Do three more years by hand before you use a letter. The birds now, less the losses, plus the young, give the last column [@cwsfws2005].

| Winter | Birds now | Lost before the next winter | Young in the next winter | Birds in the next winter |
| --- | --- | --- | --- | --- |
| 1996 | 160 | 8 | 30 | 182 |
| 1997 | 182 | 17 | 18 | 183 |
| 1998 | 183 | 12 | 17 | 188 |
| 1999 | 188 | 17 | 9 | 180 |

The last number of each line is the first count of the line below. This is the idea of the whole chapter: what comes out of one step goes into the next.

## From the books to a rule

Now use letters. Let $t$ count the winters since the first one, so 1996 is $t = 0$ and 1997 is $t = 1$. Let $N_t$ be the number of birds in winter $t$. The small $t$ is a name tag and not a factor. In the words of Chapter 1, What a model is for, $N$ is the [[state-variable]]: the number that changes and that you follow.

A flock of 160 lost 8 birds, and one of 80 would perhaps lose 4. So it helps to count per head. Let $d$ be the losses per head in one step, and $b$ the young per head in one step. Then the losses are $d N_t$, the young are $b N_t$, and the books read
$$ N_{t+1} = N_t - d N_t + b N_t. $$ {#eq:f5-02-books}

::: definition def:f5-02-difference-equation (Difference equation) {lean="none: a name for a kind of rule, with no statement to prove"}
A **difference equation** is a rule that gives the state of a system after a step from its state before the step. Together with a first value it gives the whole row of states.
:::

The name comes from the difference $N_{t+1} - N_t$, the change in one step. The rule is also called a map, because it sends one number to another.

::: example ex:f5-02-one-crane-year (Births and losses per head)
From 1996 to 1997 the flock had $N = 160$ birds, lost $8$ and gained $30$. The losses per head are $d = 8/160 = 0.050$, and the young per head are $b = 30/160 = 0.188$ (rounded). Put them back into @eq:f5-02-books:
$$ 160 - 0.050 \times 160 + 0.1875 \times 160 = 160 - 8 + 30 = 182. $$
The numbers $b$ and $d$ have no unit, because they are birds per bird. But they belong to a step of one year.
:::

The numbers $b$ and $d$ are the parameters of the rule: numbers that the rule holds fixed while the state changes ([[model-parameter]]). But in the four years of the table the losses per head were 0.050, 0.093, 0.066 and 0.090. When the next section holds them fixed, that is an assumption.

## What the step hides

The step is a year, because people count once a year. The books do not say when in the year a bird died. They hide age too. A crane is three years old at the earliest when it first nests [@cwsfws2005], but in @eq:f5-02-books each bird counts the same. A flock of 100 chicks and one of 100 old birds would get the same forecast. For age groups you need several state variables, and @sec:beetles-in-a-jar has three.

A rule with steps fits best when life itself goes in steps. Many insects of mild climates have one generation in a year: the adults are gone when the young grow up [@may1976]. A crane lives for many years, and here the step comes from the count. For things that change at every moment, Chapter 3, Rates of change, makes the step smaller and smaller until it is gone.

::: check chk:f5-02-next-year
In the winter of 2000 the flock had 180 birds. Before the next winter 19 were lost, and 15 young arrived. Find the next count, and find $b$ and $d$ for this step.
:::

::: check chk:f5-02-name-the-parts
In @eq:f5-02-books, which letters are parameters and which one is the state variable? What does the small $t+1$ mean?
:::
