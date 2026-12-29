---
title: Noise and lean
---

Two people throw darts. The darts of the first lie all over the board, but around the middle. The darts of the second stick in one tight clump, a hand's breadth to the upper right of the middle. Which of the two throws better?

The first one needs more darts: the middle of twenty darts will be close to the middle of the board. The second one can throw a thousand, and the clump gets fuller and stays where it is. Someone has to move the board, or the feet.

## Two balances

Now take away the board. In a measurement you see the darts, and nobody has drawn the target. @fig:f7-01-targets-and-balances (b) shows it with two balances.

::: figure fig:f7-01-targets-and-balances {fig=f7-01-targets-and-balances width=1 alt="Panel a: on the left target twelve shots are scattered around the middle, on the right one they sit in a tight clump to the upper right. Panel b: a line from 9.7 to 10.5 grams with five points for each balance. Balance A: from 9.83 to 10.21, with the mean on 10.00. Balance B: from 10.28 to 10.32, with the mean at 10.30. A dashed line marks the known weight of 10.00 grams."}
(a) Noise on the left, a lean on the right. (b) The same weight of \qty{10.00}{g} put on two balances five times each. Balance A trembles, and balance B leans. The triangles mark the means. Without the dashed line nobody could tell which of the two is wrong. Example with made-up numbers.
:::

::: example ex:f7-01-two-balances (Which balance do you take?)
*Example with made-up numbers.* A weight of 10.00 g stands five times on each balance.

Balance A shows 10.21, 9.85, 10.02, 9.83 and 10.09. The mean is $50.00/5 = 10.00$ and the standard deviation 0.16.

Balance B shows 10.31, 10.29, 10.30, 10.32 and 10.28. The mean is $51.50/5 = 10.30$ and the standard deviation 0.016.

Balance B repeats itself ten times better, and it is wrong by 0.30 g each time. *What do you do?* With A you weigh more often: after 25 weighings the standard error is $0.16/\sqrt{25} = 0.032$. With B you find the lean once, with a known weight, and take 0.30 off each reading. After that B is the better balance.
:::

These two kinds of error have names. In daily work people call them noise and bias.

::: definition def:f7-01-random-error (Random error) {lean="none: a name for a part of a measurement error"}
The **random error** of a measurement is the part of its error that changes from one repetition to the next, without a rule, so that it gets smaller and smaller in a mean.
:::

::: definition def:f7-01-systematic-error (Systematic error) {lean="none: a name for a part of a measurement error"}
The **systematic error** of a measurement is the part of its error that stays the same, or follows a rule, when you repeat the measurement in the same way. It stays in the mean, however often you repeat.
:::

Volume F4 met the second kind as [[sampling-bias]]. Here it sits in a tube, a gel or a camera.

## Noise that no care can remove

Practice makes the noise of clumsy hands smaller. Some noise comes from counting itself, and no practice helps.

In 1907 a chemist who signed as "Student" counted yeast under the microscope. How sure is such a count? Student spread the yeast in a thin layer of warm gelatine, let it set so that no cell could swim, and counted 400 small squares [@student1907]. The squares held 1,872 cells, or 4.68 for each. But 20 squares held one cell, 86 held four, and two held twelve. @fig:f7-01-yeast-squares shows them all.

::: figure fig:f7-01-yeast-squares {fig=f7-01-yeast-squares width=1 alt="Panel a: a field of 20 times 20 squares with dots for cells. Panel b: columns show how many squares held 0 to 12 cells: 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2. Points close to their tops mark what chance gives."}
(a) A field of 400 squares with the counts of Student in an invented order: the paper gives how many squares held each number, and the places of the cells are drawn by lot. (b) How many squares held 0, 1, 2 and more cells. The points are what chance by itself would give. Numbers from Student, 1907 [@student1907].
:::

If cells lie down wherever they happen to, some squares get many and some few. Student calculated which numbers to expect from chance, and panel (b) has them as points. They lie close to the counts. So the spread is that of chance, and a better microscope would not make it smaller.

There is a rule in it. For things that fall by chance and one by one, the standard deviation of a count is close to the square root of its mean.

::: example ex:f7-01-brewery-count (How sure is a count of yeast?)
In Student's 400 squares the mean was $1872/400 = 4.68$ cells. The square root is $\sqrt{4.68} = 2.16$. The standard deviation of the 400 counts was 2.11, and that is nearly the same.

*For all squares together* the count of 1,872 has an uncertainty near $\sqrt{1872} = 43$, and $43/1872 = 0.023$, or 2.3 percent.

*For only 20 squares,* about 94 cells, it would be near $\sqrt{94} = 9.7$, a tenth of the count. A count four times as sure needs sixteen times as many cells.
:::

Student named two sources of error at the start of the paper. The cells never lie evenly over the squares, and the drop may not be like the rest of the liquid [@student1907]. The first is noise, and more squares help against it. The second is a lean. If the yeast had sunk before the drop was taken, ten thousand squares would give a sure and wrong number.

## A lean is quiet

Go back to the poster. Its bars show noise, for bars are made from differences between repetitions. A lean makes no such difference, so no bar shows it.

Nor is every lean harmful for a comparison. Look at two kinds.

*A lean that multiplies.* The camera shows each band 1.3 times too dark. Then cool and warm are both too large by the same factor, and the ratio does not feel it. This is @prop:f7-01-equal-loss over again.

*A lean that adds.* The sheet itself is a little grey, and that grey is counted with each band. Say that 100 and 300 are the true values and the sheet adds 50 to both. You read 150 and 350, and the ratio is $350/150 = 2.33$ in place of 3. An added grey pulls each ratio towards 1. So a reader asks how the grey of the sheet was taken off, and the best answer is a lane with no protein in it, a [[blank]].

How do you find a lean, if repetition cannot show it? There are two ways, and both bring in something from outside.

- *A known sample.* This is a known weight on the balance, or a lane with a known amount of the pure protein. The next section makes a ruler out of it.
- *Another method.* Ask the same question of the same cells by a method that shares no step with the first. Two methods may both lean, but seldom alike.

::: check chk:f7-01-sort-the-errors
Noise or lean? (a) The pipette, the tool that measures drops, gives 2 percent less than it says, each time. (b) The hand of the person at the pipette trembles. (c) The gel of the warm samples was run on Monday and that of the cool samples on Friday, with a fresh dye. (d) A flask happened to stand in the warm corner of the shaker.
:::

