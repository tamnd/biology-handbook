---
title: Price's equation
---

The chapter has two rules now, one for the share of an allele and one for the mean of a trait. Is there one rule behind them?

George Price found it, and it filled two pages of *Nature* in 1970 [@price1970]. It needs no genes, no random mating and no straight line. It needs parents, young and a trait that you can measure. Take it slowly, with a pencil and the table below.

## A table for four parents

Four parents, an example with made-up numbers. The trait is the number of spots on a beetle. For each parent write four things: its value $z$, the number $w$ of its young, the mean value of these young, and the change $d$ from the parent to its young.

| Parent | Spots $z$ | Young $w$ | Mean spots of its young | Change $d$ |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0 | no young | 0 |
| 2 | 4 | 2 | 4 | 0 |
| 3 | 6 | 2 | 5 | -1 |
| 4 | 8 | 4 | 7 | -1 |
| Mean | 5 | 2 | | |

The mean of the parents is $\bar{z} = 5$. The mean number of young is $\bar{w} = 2$. (Parent 1 has no young, so its change plays no part, and we write 0.)

Now find the mean of the eight young. Two of them come from parent 2, with the mean 4. Two come from parent 3, with the mean 5. Four come from parent 4, with the mean 7. Together they have $8 + 10 + 28 = 46$ spots, and the mean is $46 / 8 = 5.75$. The mean rose from 5 to 5.75, so the change is $\Delta \bar{z} = 0.75$.

@fig:e1-06-price shows the same families. Two things happened at once, and they pull in different directions. Parents with many spots left more young, which pushes the mean up. But young of spotted parents have fewer spots than their parents, which pushes it down. Price's equation measures each push.

::: figure fig:e1-06-price {fig=e1-06-price width=1 alt="Two panels. Panel a: a scale of spots from 2 to 8 with four parents in the upper row at 2, 4, 6 and 8, and lines from each parent to the mean of its young in the lower row: no young for the first, 2 young at 4, 2 young at 5, 4 young at 7. Panel b: three arrows on a scale of the mean: from 5 up to 6.5, labelled selection plus 1.5; from 6.5 down to 5.75, labelled passing on minus 0.75; and the total from 5 to 5.75, labelled plus 0.75."}
Four parents and their eight young, an example with made-up numbers. (a) Each line joins a parent to the mean of its young, and the number of dots is the number of young. (b) The change of the mean, split in the two parts of Price's equation.
:::

## The push of selection

First pretend that each young is a perfect copy of its parent. Then the eight young have the values 4, 4, 6, 6, 8, 8, 8, 8, with the mean 6.5. Selection by itself would move the mean by 1.5.

The equation gets this number from a quantity called the *covariance* of $w$ and $z$, written $\operatorname{cov}(w, z)$. The covariance says whether two things go together. For each parent, take how far $w$ lies above its mean and how far $z$ lies above its mean, and multiply the two. Then take the mean of the products.

| Parent | $w - \bar{w}$ | $z - \bar{z}$ | Product |
| --- | --- | --- | --- |
| 1 | -2 | -3 | 6 |
| 2 | 0 | -1 | 0 |
| 3 | 0 | 1 | 0 |
| 4 | 2 | 3 | 6 |

The products add to 12, and their mean is $12/4 = 3$. So $\operatorname{cov}(w, z) = 3$. It is positive, because parents with more spots had more young. If they had fewer young, it would be negative. If spots and young had nothing to do with each other, it would be near 0. Divide it by the mean fitness: $3 / 2 = 1.5$, the push of selection.

## The push of passing on

Now drop the pretence. The young differ from their parents by $d$, and a parent with many young counts many times. So multiply $w$ by $d$ for each parent and take the mean: $0$, $0$, $-2$ and $-4$ add to $-6$, and the mean is $-1.5$. Divide by the mean fitness again: $-1.5/2 = -0.75$.

The two pushes add to $1.5 - 0.75 = 0.75$, the change that you found by counting.

::: proposition prop:e1-06-price (Price's equation)
Take a finite population of parents. Parent number $i$ has the value $z_i$ of a trait and leaves $w_i$ young, and the mean value of its young is $z_i + d_i$. Each young has one parent in the list, and the mean number of young $\bar{w}$ is above 0. Then the mean of the trait changes from the parents to the young by
$$ \Delta \bar{z} = \frac{\operatorname{cov}(w, z)}{\bar{w}} + \frac{\overline{w d}}{\bar{w}}. $$
:::

The small letter $i$ is the number of the parent in the list. The long bar in $\overline{w d}$ means: multiply $w$ by $d$ for each parent, then take the mean. The first part is the change by selection. The second part is the change between parents and their own young.

::: proof
The young of parent $i$ add up to $w_i (z_i + d_i)$. The mean over all young is the sum of these over all parents, divided by the number of all young. Divide the top and the bottom by the number of parents, and the sums become means. So the mean of the young is $\overline{w z}/\bar{w} + \overline{w d}/\bar{w}$.

The covariance can be written in a second way: multiply out the product $(w - \bar{w})(z - \bar{z})$ and take the mean, and you get $\operatorname{cov}(w, z) = \overline{w z} - \bar{w}\,\bar{z}$. So $\overline{w z}/\bar{w} = \operatorname{cov}(w, z)/\bar{w} + \bar{z}$. Put this in and take away $\bar{z}$. What is left is the statement.
:::

::: lean prop:e1-06-price
:::

## What it is for

The equation is not a law about nature that a test could break. It is bookkeeping: it is true for each table of parents and young. Its use is that it asks two plain questions of any case. Does the trait go with the number of young? And how do young differ from their parents?

The other rules of the chapter are special cases. Let $z$ be 1 for each copy of the allele $A$ and 0 for each copy of $a$. Then $\bar{z}$ is the share $p$, a copy of $A$ gives only copies of $A$, so $d = 0$, and the first part is the formula of @prop:e1-06-allele-change. For the breeder's equation, the first part is $S$. Young keep only a part of the lead of their parents, and the second part takes the rest away, so that $h^2 S$ is left.

With sexual parents each young has two of them, and then you count each young half for the mother and half for the father. Volume E8 takes this further under the name of the [[price-equation>|Price equation]], and uses it to ask when it pays, in copies of alleles, to help a relative.

::: check chk:e1-06-price-no-link
In a population the number of young has nothing to do with the trait, and the young have on average one spot more than their parents. What are the two parts of Price's equation, and how does the mean change?
:::

::: check chk:e1-06-price-breeder
In the bean example of @sec:the-breeders-equation, $S$ was 2.5 and $R$ was 1.0, in centimetres. How large is each of the two parts of Price's equation?
:::
