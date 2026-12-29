---
title: A check value for strangers
---

You send your sunflower to a friend. Three numbers and one line: $H$ is 254.5, $r$ is 0.0969, a plant starts at 8.92, and the rule is @eq:f5-16-growth-rule. In the evening the friend writes back: "Nice plant! It had grown ten centimetres after four weeks." In your table it had grown to 90.

What happened? You wrote no units. The program of the friend counts in hours, so the friend divided the rate by 24. But the clock of this run was set to days. A number is not finished when its digits are written down.

## Four things belong to a number

Volume F1 calls it the [[provenance-of-a-number]]: a number is worth as much as the way that leads back to its source. For a parameter of a model this means four things.

| Symbol | Value and unit | What it is | Where it comes from |
| --- | --- | --- | --- |
| $h_0$ | 8.92 cm | mean height above the mark on day 0 | the curve of 1919 at $t = 0$; the plants themselves had 10 cm |
| $r$ | 0.0969 per day | growth of a small plant for each centimetre of its height | 2.303 times 0.0421 per day, the constant of the paper |
| $H$ | 254.5 cm | final mean height | the mean of 58 plants on day 84 |

: The parameters and the start of the sunflower, ready to hand over. {#tbl:f5-16-parameters}

Look at the last column of the first line. The curve does not start where the plants did: the ink mark was 10 centimetres below the tip, and the curve has 8.92 centimetres at the start. A stranger who knows the paper would "correct" your 8.92 to 10, and would mean well. One half-sentence prevents it. Say it also when a number is a guess. "Assumed" is an honest source, and an empty cell is not.

## A number that a stranger can hit

Now suppose that you had added one more line to your message: *on day 28 the model gives 90.1 centimetres.* The friend would have seen at once that something was wrong, before you did.

::: definition def:f5-16-check-value (Check value) {lean="none: this is a definition in words of a part of a hand-over; there is no statement to prove"}
A **check value** is a result of a model, with its unit, that its author prints together with the exact rule, numbers and start that give it. Whoever runs the model again compares it with their own result.
:::

A check value costs one line. It also does more than say "wrong". Because each mistake leaves its own trace, it often says *what* is wrong. In @tbl:f5-16-faults somebody has run the sunflower again and again, each time with one common mistake.

| What the stranger did | Height on day 28, cm | Height on day 200, cm |
| --- | --- | --- |
| Everything as you wrote it | 90.1 | 254.5 |
| Started at 10 cm in place of 8.92 | 97.1 | 254.5 |
| Took $r = 0.0421$, the constant for the common logarithm | 26.9 | 253.0 |
| Took the rate for one hour with a clock in days | 9.95 | 19.2 |
| Went in straight steps of one week | 61.5 | 254.5 |

: One model, four mistakes, two possible check values. Each line has one change, and all else is as in @tbl:f5-16-parameters. {#tbl:f5-16-faults}

Read the last column first. On day 200 the right plant has 254.5 centimetres, and so has nearly every wrong one. Each S-curve ends at its limit, whatever happened on the way. So day 200 is a bad check value: it shows only whether $H$ is right. Day 28 is a good one. The plant is in the middle of its fast growth, and each mistake pulls it to another place.

::: example ex:f5-16-start-rate (The cheapest check value)
At the start you need no run at all, only the rule and a calculator:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \qty{0.0969}{d^{-1}} \times \qty{8.92}{cm} \times \Bigl( 1 - \frac{8.92}{254.5} \Bigr) = \qty{0.834}{cm/d}. $$
A plant that grows 0.8 centimetres on its first day is a plant that you can believe. Whoever finds 0.035 has confused hours with days. No step size can spoil this number, so give it first.
:::

A useful set has three or four values: the rate of change at the start, one or two values where the curve is steep, and one near the end. Give at least three digits and say how you calculated them. For the sunflower: 0.834 centimetres per day at the start, then 17.00 on day 7, 90.06 on day 28 and 227.01 on day 56.

*What it cannot do.* Check values say that two people have run the same model. If you made a mistake *before* you printed them, a careful stranger will repeat it faithfully. Reed and Holland printed the growth of each week beside the height, and this caught their slip. So check yourself in two ways, for example once with the closed formula and once with small steps.

::: check chk:f5-16-read-the-trace
Three strangers run the sunflower of @tbl:f5-16-parameters. They report 97, 27 and 254 centimetres on day 28. The last one adds: "I have 254 on day 0 too." What did each of them do?
:::

::: check chk:f5-16-empty-cell
A paper on snails gives "growth rate 0.2, starting mass 5". Write down the questions that you would ask the authors.
:::

The last line of @tbl:f5-16-faults is of another kind. This stranger had each number and each unit right, and typed no wrong sign. What is wrong with a step of one week?
