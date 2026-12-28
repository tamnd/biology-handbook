---
title: Why it fools you
---

Why does counting the looks shrink the error bars when the biology has not changed? The answer is in one word: the looks at one unit are alike. Two cells from the same mouse are more like each other than two cells from two different mice, because they share the mouse. When measurements come in clusters like this, each extra look inside a cluster tells you less than a look at a fresh cluster would, because it mostly repeats what the cluster already said.

Put a number on the likeness. Call r the correlation inside a unit, a number from 0 to 1 that says how alike two looks at the same unit are. If r is 0 the cells of a mouse are no more alike than cells of different mice, and a cell is as good as a mouse. If r is 1 the cells of a mouse are identical, and a hundred of them carry no more than one. Real tissue sits between, often well above 0, because cells of one animal share its genes, its hormones and its state on the day.

The spread of an average depends on r. If you average m looks from one unit, the variance of that average is not the tidy $\sigma^2/m$ you would get from m independent draws. It carries an extra factor:

::: proposition prop:f4-04-alike-looks (The variance of a mean of alike looks)
Average $m$ looks at one unit. Let each look have the variance $\sigma^2$, and let any two different looks have the correlation $r$. Then
$$ \operatorname{Var}(\bar{x}) = \frac{\sigma^2}{m}\,\bigl(1 + (m-1)\,r\bigr). $$
:::

::: proof
The variance of a sum is the sum of the covariances over all ordered pairs of looks. Each of the $m$ pairs of a look with itself gives $\sigma^2$. Each of the other $m(m-1)$ pairs gives $r\sigma^2$. So the sum of the looks has the variance $m\sigma^2\bigl(1 + (m-1)r\bigr)$. The mean is this sum divided by $m$, and that divides the variance by $m^2$.
:::

::: lean prop:f4-04-alike-looks
:::

Read the factor $1 + (m-1)r$. When r is 0 it is 1, and the variance falls like $1/m$, the honest reward for m independent looks. When r is above 0 the factor is larger than 1, so the variance falls more slowly, and the gain from each extra look fades. When r is 1 the factor is m, which cancels the $1/m$ outright, so a hundred looks are worth one. This factor is why extra cells stop helping so soon, and why the pooled count lies: the test for the pooled study uses $\sigma^2/300$, the honest spread is larger by the factor, and the gap between them is the false confidence.

::: simulation sim:f4-04-pseudo (Repeats fool the count) {sim=pseudo}
The simulation `pseudo` makes animals with many cells each, with a chosen spread between animals and a chosen spread within an animal, so the correlation r inside an animal is known. It then measures the spread of the group mean two ways, once counting every cell as its own unit and once counting each animal as a unit, and compares them. The check: the variance of the mean grows, over the independent-count value, by the factor $1 + (m-1)r$, for m cells for each animal and correlation r inside the animal. The run shows that for r well above 0 the pooled count badly understates the spread, and that past a handful of cells per animal the extra cells barely move the honest spread.
:::

The effect on the p value follows the same path. A test turns a difference into a p value by weighing it against the spread. Feed it the small pooled spread and a middling difference crosses the line into significance; feed it the honest spread and the same difference may not. The sharp p value of the opening study, near zero on three hundred cells, would soften to an ordinary, unsure number on three mice. Nothing about the drug changed. Only the count did, and with it the spread the test was handed.

There is a plain way to see the whole trouble: ask how many fresh draws from the variation you care about your study has. That number is the count of units, not the count of looks. It is sometimes called the effective sample size, the number of truly independent measurements your clustered data is worth. For the opening study it is near three per side, not three hundred, and no amount of extra cells lifts it past the number of mice.

::: check chk:f4-04-read-the-factor
In the factor $1 + (m-1)r$, take m as 100 cells per mouse. (a) What is the factor if r is 0? (b) What is it if r is 0.1? (c) By roughly what number does the honest spread of the mean differ from the pooled estimate when r is 0.1, and what does that do to the error bar?
:::

::: check chk:f4-04-effective-n
A study measures 50 cells from each of 4 mice, 200 cells in all, and the correlation inside a mouse is high. Is the effective sample size closer to 200 or to 4? Say why in one sentence.
:::
