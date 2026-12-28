---
title: Swap the labels
---

"Two lanes always differ a little," says Mai's brother. "You could have got your 2.2 with two fences."

It is the right question. Even two stretches of the same fence give different counts. How large a mean difference can luck make? You could look it up in a formula. You can also count it, with a coin and patience.

## If the words meant nothing

Suppose that "hedge" and "fence" are empty words, and that the two stretches of a pair are alike in all that matters. Then pair 1 still has the counts 6.5 and 3. But which of them carries the word hedge is a toss of a coin. Swap the two labels, and the difference of 3.5 becomes minus 3.5. The size stays and the sign turns.

@fig:l5-14-swap-strip shows the whole test in four steps.

::: mechanism mech:l5-14-swap-the-labels (Counting what luck can do)
1. *Take the real differences.* One number for each pair, hedge minus fence, and their mean.
2. *Swap labels in some pairs.* Where the labels change places, the difference changes its sign. The counts stay as they are.
3. *Do it in every possible way.* Work out the mean each time and put a dot for it on a line.
4. *Find the real mean.* Count the arrangements that lie as far from zero as the real one, or farther, on either side.

::: figure fig:l5-14-swap-strip {fig=l5-14-swap-strip width=1 alt="Four panels, with three pairs. Panel a: three bars point up from a zero line, with 3.5, 2.5 and 5. Panel b: the middle bar has turned and points down, minus 2.5. Panel c: eight dots on a line of means from minus 4 to 4. Panel d: the same dots, and the two at the ends are filled in colour."}
The four steps with the first three pairs only. Three pairs can be labelled in eight ways.
:::
:::

Do it in full with the first three pairs. Each of three labels can stay or be swapped, so there are $2 \times 2 \times 2 = 8$ arrangements.

| Pair 1 | Pair 2 | Pair 3 | Sum | Mean |
| --- | --- | --- | --- | --- |
| 3.5 | 2.5 | 5 | 11 | 3.7 |
| 3.5 | -2.5 | 5 | 6 | 2 |
| -3.5 | 2.5 | 5 | 4 | 1.3 |
| 3.5 | 2.5 | -5 | 1 | 0.3 |
| -3.5 | -2.5 | 5 | -1 | -0.3 |
| 3.5 | -2.5 | -5 | -4 | -1.3 |
| -3.5 | 2.5 | -5 | -6 | -2 |
| -3.5 | -2.5 | -5 | -11 | -3.7 |

Two of the eight are as far from zero as the real mean: the first and the last. Two in eight is one in four. If the labels meant nothing, one study in four would look like this. Three pairs cannot settle it, though all three agree.

## Eight pairs, counted out

With eight pairs there are $2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 = 256$ arrangements. You need not write them all, for only those near the ends matter.

::: example ex:l5-14-count-the-tail (How many of 256 are as far out?)
*The top.* If all differences were positive, the sum would be $3.5 + 2.5 + 5 + 1 + 3 + 4 + 2 + 0.5 = 21.5$.

*What a minus costs.* A difference that turns negative lowers the sum by twice its size. In the real data only the 2 of pair 7 is negative: $21.5 - 2 \times 2 = 17.5$.

*Which are as high, or higher?* Those whose negative differences add up to 2 at most. There are five: none; only the 0.5; only the 1; the 0.5 and the 1; only the 2, which is the real one.

*The other end.* Turn every sign, and you have five more at the bottom. That makes 10 of 256, and $10 / 256 = 0.039$.
:::

@fig:l5-14-all-swaps shows the 256 means. The real one stands far out on the slope.

::: figure fig:l5-14-all-swaps {fig=l5-14-all-swaps width=1 alt="A heap of 256 dots over an axis of mean differences from minus 3 to 3. The heap is highest near 0 and thin at both ends. Five dots at 2.2 and beyond on the right and five at minus 2.2 and beyond on the left are filled in colour, and a line marks the real mean, 2.2."}
Every arrangement of the eight pairs is one dot. The ten coloured dots lie as far from zero as the real mean, or farther.
:::

If the labels meant nothing, about four studies in 100 would give a mean as far from zero as this. That is rare, and it is not never. The share is a [[p-value>]], the heap is a [[null-distribution>]], and the whole is a [[permutation-test>]]. Volume F4 builds all three with care.

Keep one thing in mind. The share is worked out for a world in which the labels are empty. It is not the chance that they are.

## A quicker test

Forget the sizes, and count only who won. The hedge won seven of eight pairs. One arrangement has eight wins, and eight have seven. That makes $1 + 8 = 9$, and with the other side 18 of 256: $18 / 256 = 0.07$. This is the *sign test*. It is quick, and it throws away that the wins were large and the loss was not.

Which of the two counts? The one in the plan. If you try both and keep the smaller number, the number no longer means what it says. Volume F4 calls this [[p-hacking>]].

## How much, and how sure?

A small share says that luck is a poor story. It does not say how much richer the hedge is. For this give the mean difference, 2.2 kinds, with a range. The method of Volume F4 for a [[confidence-interval>]] gives 0.3 to 4.1 kinds. So the difference may be small or large, and the study says little about which.

::: check chk:l5-14-four-pairs
Four pairs have the differences 2, 1, 3 and -1. How many arrangements are there? How many are as far from zero as the real sum, or farther? What do you say?
:::

## Ten minutes

Sit at a table with a coin. Write the eight sizes in a column: 3.5, 2.5, 5, 1, 3, 4, 2, 0.5. Throw the coin for each: heads is plus, tails is minus. Add up and divide by eight. Do this ten times and mark the ten means on a line. How often did your coin reach 2.2 or minus 2.2? Expect never, or once.

The coin has done its work. What may An tell the neighbours?
