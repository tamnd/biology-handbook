---
title: Two predictions
---

Think of twenty tubes. In each, a culture grows from a few cells to many millions, apart from all the others. Nobody has added phage. Now each culture meets the phage on its own plate, and you count the resistant colonies. What will the twenty counts look like?

If the contact account holds, nothing of interest happened in the tubes. The twenty cultures are twenty equal crowds of sensitive cells. Each cell then has the same small chance to become resistant. The number in one plate is the number of rare lucky cells in a large crowd, and it varies by chance only. Such counts lie near their mean. If the mean is 10, most plates have between 4 and 16.

If the growth account holds, the tubes have histories. A mutation can come at any division, early or late, and the time makes a large difference. Follow one mutant cell in the steps below.

::: mechanism mech:e1-04-jackpot (How one early mutation makes a jackpot)
1. One sensitive cell starts the culture. All its descendants are sensitive as long as no copying error changes the protein that the phage fastens to.
2. At one division an error occurs, and one of the two new cells is resistant. In @fig:e1-04-jackpot-strip this is the second round of division, when the culture has four cells.
3. Both kinds of cell go on dividing. The resistant cell has resistant daughters, so the family of mutants doubles in each round, with no further mutation.
4. When the culture is full, the family is large, because it had many rounds to grow. The phage removes the sensitive cells, and the plate shows a crowd of colonies. Had the same error come in the last round, the plate would show one.

::: figure fig:e1-04-jackpot-strip {fig=e1-04-jackpot-strip width=1 alt="Four panels of a family tree of cells that grows downwards. Panel 1, one sensitive cell: a single open circle at the top. Panel 2, one error: two rounds of division give four cells, and one of the four is a filled circle in the accent colour. Panel 3, the family doubles: a third round gives eight cells, of which two neighbours are filled. Panel 4, the count: a fourth round gives sixteen cells, of which four neighbours are filled, and the open cells are drawn in a light colour."}
One mutation, followed through a growing culture. Open circles are sensitive cells and filled circles are resistant ones. Panels (a) to (d) show steps 1 to 4. A mutation in the second of four rounds gives four resistant cells of sixteen.
:::
:::

A culture in which a mutation came early holds a large family of mutants. It has a name taken from the slot machine.

::: definition def:e1-04-jackpot (Jackpot culture) {lean="none: a definition of life science with no formal content"}
A **jackpot culture** is a culture with many more mutants than most cultures of the same size, because one mutation occurred early in its growth and the mutant cell left a large family.
:::

Jackpots must be rare, and the reason is in the numbers. A culture that doubles has few divisions early and many late. The first round has one division, the second has two, the third has four, and half of all divisions happen in the last round. So most mutations come late and leave small families. An early one is improbable, but it counts for a great deal when it comes. The growth account therefore predicts many plates with none or few, and now and then a plate with a crowd.

::: example ex:e1-04-family-tree (Reading a family tree of cells)
A culture grows from one cell through five rounds of division to $2^5 = 32$ cells. At the end, 8 of the 32 are resistant, and all 8 descend from one mutant. In which round did the mutation come?

The family doubled in each round after it began. It reached 8 cells, and $8 = 2^3$, so three rounds followed the mutation. There were five rounds in all, so the mutant was born in round $5 - 3 = 2$. After round 2 the culture had four cells, and one of the four was the mutant. The share agrees: 1 of 4 is the same as 8 of 32.

Now change one thing. With the same 8 resistant cells from 8 separate mutations in the last round, the count is the same and the history is different. One culture cannot tell the two apart. Many cultures can, because eight separate mutations in one culture would be common only if a culture with none were rare.
:::

You now need a number for the spread. Volume F4 gave you the variance $s^2$: the mean squared distance of the counts from their mean. For counts of rare events there is a useful yardstick. When many units each have the same small chance, and none affects another, the variance of the count is close to its mean. Counts with a mean of 10 then have a variance near 10. So divide the one by the other.

::: definition def:e1-04-variance-to-mean (Variance-to-mean ratio) {lean="none: a ratio of two statistics, with no claim to prove"}
The **variance-to-mean ratio** of a set of counts is their variance divided by their mean, $s^2 / \bar{x}$. It is close to 1 when the counts are of rare events that happen independently, each unit with the same small chance. A ratio far above 1 says that the events come in clusters, or that the units are not alike.
:::

Why 1? Think of a crowd of $N$ cells, each resistant with the same chance. The number of resistant cells follows the [[binomial-distribution]], whose variance is the mean times the chance that a cell is *not* resistant. When resistance is rare, that last chance is almost 1, so the variance is almost the mean.

::: example ex:e1-04-ratio-of-ten (The ratio for ten counts)
Ten samples gave the counts 4, 2, 2, 1, 5, 2, 4, 2, 4 and 7. They are real counts, and the next section says where they come from. The sum is 33, so the mean is $\bar{x} = 3.3$. The squared distances from the mean add to 30.1. Divide by one less than the number of samples:
$$ s^2 = \frac{30.1}{9} = 3.34, \qquad \frac{s^2}{\bar{x}} = \frac{3.34}{3.3} = 1.01. $$
The ratio is close to 1. These counts vary as rare, independent events do, and they give no sign of families.
:::

So the two accounts, which agree on every single plate, disagree about a set of plates. The table puts the predictions side by side.

::: compare cmp:e1-04-two-accounts (What each account predicts)
| | Contact | Growth |
| --- | --- | --- |
| When the change happens | When the phage arrives | At some division before |
| What one resistant cell stands for | One event | A member of a family, small or large |
| Many samples of one culture | Ratio near 1 | Ratio near 1 |
| Many separate cultures | Ratio near 1 | Ratio far above 1 |
| Plates with none, when the mean is 10 or more | Almost never | Often |
:::

The third row deserves a second look. Samples from *one* culture come from one crowd with one history, so both accounts predict a ratio near 1. If the ratio for samples were large, the trouble would lie in the counting or the spreading, and the experiment would say nothing. This row is the control.

::: check chk:e1-04-which-row
Two sets of ten plates both have a mean of 8. Set A has a variance of 9, and set B has a variance of 300. Give the variance-to-mean ratio of each. Which set could be ten samples of one culture?
:::

::: check chk:e1-04-early-late
A culture grows through 20 rounds of division. Compare the number of mutants at the end when one mutant is born in round 12 and when one is born in round 20.
:::

::: check chk:e1-04-why-jackpots-rare
Why does the growth account predict that jackpot cultures are rare, although a mutation is equally probable at each division?
:::
