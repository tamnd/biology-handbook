---
title: Are Mendel's counts too good?
---

In 1911 R. A. Fisher was a student at Cambridge, 21 years old, and he gave a talk to other students. He said in passing that Mendel's results all fall within the limits of probable error, and that this was interesting [@pires2010]. A counted ratio should miss the true one now and then by a good deal. Mendel's did not.

This section does the arithmetic. The next asks who or what made the counts so good.

## Seven tables by hand

Here are the seven crosses with one character each. The counts are Mendel's [@mendel1866].

| Character | Counted | $\chi^2$ |
| --- | --- | --- |
| round or wrinkled seeds | 5,474 and 1,850 | 0.263 |
| yellow or green seeds | 6,022 and 2,001 | 0.015 |
| grey-brown or white seed coat | 705 and 224 | 0.391 |
| smooth or pinched pods | 882 and 299 | 0.064 |
| green or yellow pods | 428 and 152 | 0.451 |
| flowers along the stem or at the end | 651 and 207 | 0.350 |
| long or short stem | 787 and 277 | 0.607 |

: The seven crosses of 1866 in the generation that splits 3 to 1. {#tbl:f9-07-seven}

::: example ex:f9-07-round-seeds (The first row in full)
Mendel counted 7,324 seeds from 253 hybrid plants. Three quarters are 5,493 and one quarter is 1,831. Both counts miss by 19 seeds. So $\chi^2 = \frac{19^2}{5493} + \frac{19^2}{1831} = 0.263$.
:::

One row looks good. All seven show something else. @fig:f9-07-seven-ratios draws the seven ratios with the width that chance gives them. In honest counts, about one in three should lie outside its bar of one standard error. None does.

::: figure fig:f9-07-seven-ratios {fig=f9-07-seven-ratios width=1 alt="Seven rows, one for each character. The axis is the share of the dominant form, with a dashed line at 75 percent. Each row has a grey bar of one standard error to each side of 75 and a red dot for the counted share, from 73.8 to 75.9. All seven dots lie inside their bars."}
The seven crosses of @tbl:f9-07-seven. Red dots: the share of the dominant form that Mendel counted. Grey bars: 75 percent, with one standard error to each side for a count of that size.
:::

## Why the mean is the number of classes minus one

How large should $\chi^2$ be when the ratio is right and only chance is at work? Try the smallest case first: one seed and two classes, with the chances $\frac34$ and $\frac14$. The expected counts are 0.75 and 0.25.

| The seed is | Chance | $\chi^2$ | Chance times $\chi^2$ |
| --- | --- | --- | --- |
| round | $\frac34$ | $\frac{0.25^2}{0.75} + \frac{0.25^2}{0.25} = \frac13$ | $\frac14$ |
| wrinkled | $\frac14$ | $\frac{0.75^2}{0.75} + \frac{0.75^2}{0.25} = 3$ | $\frac34$ |

: The two things that one seed can do. The last column adds up to 1. {#tbl:f9-07-one-seed}

::: proposition prop:f9-07-mean-of-chi-square (The mean of chi-square)
Let $n \ge 1$ seeds fall into $k$ classes, each seed on its own, with the chances $p_1, \dots, p_k$. Each chance is above 0, and they add up to 1. Let $O_i$ be the count in class $i$, and
$$ \chi^2 = \sum_{i=1}^{k} \frac{(O_i - n p_i)^2}{n p_i}. $$
Then the mean of $\chi^2$ is $k - 1$, for each $n$.
:::

::: proof
Look at class $i$. Each seed falls into it with the chance $p_i$, so give the seed the value 1 if it does and 0 if not. The mean of this value is $p_i$, and its variance is $p_i(1-p_i)$. The count $O_i$ is the sum of $n$ such values. Its mean is $n p_i$. The seeds are independent, so the variances add, and the mean of $(O_i - n p_i)^2$ is $n p_i (1 - p_i)$.

Divide by $n p_i$. The mean of the part of class $i$ is $1 - p_i$. Now add up the $k$ classes. The ones add up to $k$, and the chances add up to 1, so the mean of the whole sum is $k - 1$.
:::

The number of seeds has dropped out. With forty seeds or with eight thousand, an honest $\chi^2$ for two classes is 1 in the mean. Volume G1 calls $k - 1$ the number of [[degrees-of-freedom>]] (@sec:degrees-of-freedom-and-a-critical-value). Here you see where the number comes from.

For the seven crosses the mean of the sum is therefore 7. The last column of @tbl:f9-07-seven adds up to 2.14. In honest series the sum is as small as this about 5 times in 100, so this is weak evidence. But Mendel printed more than seven tables.

::: lab lab:f9-07-mendels-counts-again (Mendel's counts again) {kind=data data=mendel-counts minutes=70}
*Question.* Do the counts of 1866, taken together, lie as far from the expected ratios as honest chance would put them?

*Your prediction.* How many of the 23 tables will have a $\chi^2$ above $k - 1$: about half, more, or fewer?

*Work.*

1. Open the file `mendel-counts.csv`. Rows with the same name in the column `table` belong together. The column `chance` has the share that Mendel's rule gives.
2. For each table add up the counts to get $n$. The expected count of a class is $n$ times its chance. Calculate $\chi^2$ as in @ex:f9-07-round-seeds. Do the group `F2` by hand and the others in a table program.
3. For each group add the $\chi^2$, and add $k - 1$. Leave out the group `extra`: the plants from its seeds are counted in the group `two`.
4. Compare your sums with @tbl:f9-07-groups.

*What you should see.* The sum for all groups is 41.6, and the mean is 84. Two of the 23 tables are above their mean: the pod colour test with 2.0 and the stem length test with 1.28.

*What could be wrong.* The law for the sum takes the tables to be independent. The twenty single plants are a part of the first two tables, so their seeds are counted twice. Leave them out, and the sum is 29.1 with a mean of 64. The picture stays.
:::

| Group | $\chi^2$, sum | Mean, sum of $k-1$ | Chance of a sum so small |
| --- | --- | --- | --- |
| seven crosses, 3 to 1 | 2.14 | 7 | 0.05 |
| eight tests, 2 to 1 | 5.17 | 8 | 0.26 |
| two characters | 2.81 | 8 | 0.05 |
| three characters | 15.32 | 26 | 0.05 |
| pollen and eggs | 3.67 | 15 | 0.001 |
| twenty single plants | 12.49 | 20 | 0.10 |
| all | 41.61 | 84 | 0.00003 |

: Fisher's groups, calculated again from the data set. The last column is our own calculation from the chi-square law. {#tbl:f9-07-groups}

In 1936 Fisher, by then a professor, printed this sum. His table says that chance gives a fit as good or better in 7 of 100,000 series. The exact law gives about 3, and a computer simulation by Pires and Branco gave 2 [@fisher1936; @pires2010]. @fig:f9-07-chi-groups shows Mendel far out in the tail. Most groups could pass by themselves. All together cannot.

::: figure fig:f9-07-chi-groups {fig=f9-07-chi-groups width=1 alt="Panel a: for each of six groups a white bar for the mean of chi-square and a shorter red bar for the value from Mendel's counts. Panel b: a bell-shaped curve over the sum of chi-square with its top near 84. A red line stands at 41.6, far out in the thin left end."}
**(a)** For each group, the mean of $\chi^2$ under honest chance (white) and the value from Mendel's counts (red). **(b)** The law of the sum for 84 degrees of freedom, with Mendel's total in red.
:::

Mark what the number does not say. It does not say that the ratios are wrong. They have been counted again many times. It does not say who did something, or what. A small chance tells you to look for another cause, and there may be many.

::: check chk:f9-07-dice
A classmate rolls a die 600 times and reports 100, 100, 100, 100, 100 and 100. What is $\chi^2$, and what is its mean for an honest die? Would you call this the best possible evidence for a fair die?
:::
