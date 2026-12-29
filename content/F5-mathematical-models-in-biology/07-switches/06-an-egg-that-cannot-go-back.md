---
title: An egg that cannot go back
---

In the ovary of the African clawed frog, *Xenopus laevis*, lie cells a millimetre wide. They are eggs that are not ripe yet. They have stopped before their next division, and they wait. Then a hormone comes, in the laboratory progesterone, and within hours the eggs ripen. A pale spot appears on the dark half. An egg that has done this does not turn back when the hormone is washed away [@ferrell2012]. Is the answer of such an egg whole or partial, and what holds it?

## The group looks soft

The trace of ripening inside the egg is a protein called MAPK, which is switched on when phosphate groups are fixed to it. Take groups of eggs, give each group a different strength of the hormone, crush each group together and measure how much of the MAPK is on. The result is a soft curve. With more hormone the reading goes up little by little, like a Hill curve with an exponent of about 1. Nothing in it looks like a switch.

This is the trap of the flask. James Ferrell and Eric Machleder did not crush the eggs in groups. They measured them one by one.

::: evidence ev:f5-07-single-eggs (Is one egg half on?)
*Question.* The group answers softly. Does one egg answer softly too?

*Method.* Single eggs got one of several strengths of progesterone. Then the share of the MAPK that was on was measured in each of them [@ferrell1998].

*Control.* 19 eggs got no hormone. As a further test, some eggs were kept from making new protein. In them the loop described below is cut.

*Result.* Each of the 209 eggs had more than 90 percent of the full amount or less than 10 percent. None was between. With more hormone more eggs were on, and none was more on. When the making of protein was blocked, many eggs stood between.

*Rules out.* A soft answer in each egg. The soft curve of the group is a count of eggs that have jumped.

*Open.* The test shows a sharp answer. It does not yet show that the state holds without the signal, because the hormone was still there.
:::

How can sharp eggs make a soft group? They need only differ a little from one another. Here are ten eggs with made-up thresholds.

| Hormone, in made-up units | 1 | 2 | 3 | 5 | 8 | 13 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Eggs that go on at this strength | 1 | 1 | 2 | 2 | 2 | 1 | 1 |
| Eggs that are on, of 10 | 1 | 2 | 4 | 6 | 8 | 9 | 10 |

The bottom row climbs without a jump, and yet no egg was ever half on. @fig:f5-07-frog-eggs shows the ten eggs beside the reading of the group.

::: figure fig:f5-07-frog-eggs {fig=f5-07-frog-eggs width=1 alt="Panel a, the group: seven dots of the share of eggs that are on, rising step by step from 10 to 100 percent as the hormone goes from 1 to 20. Panel b, the ten eggs one by one: ten rows of circles, with one column for each hormone strength. In each row the circles are empty up to the threshold of the egg and filled from there on."}
Sharp eggs and a soft group, with made-up numbers. (a) The reading of the group. (b) The ten eggs behind it, one row for each. The scale of the hormone is logarithmic.
:::

## The loop in the egg

The chain is as follows. The hormone lets the egg make a protein called Mos. Mos, by way of one more protein, switches MAPK on. And MAPK that is on makes the egg keep and make more Mos. All the arrows have a plus. So this is a positive loop with no minus on its way. The bend is there as well, because several steps with more than one phosphate each stand in the chain [@ferrell1998].

A loop with a bend can have two states. Whether it holds them without a signal depends on its strength, as you saw in @fig:f5-07-weak-strong. In 2003 Wen Xiong and James Ferrell tested this. Eggs that got the signal for a short time answered for good. When the loop was blocked, a signal of a short time gave an answer of a short time [@xiong2003]. So the memory needs the loop, and it is not only a slow fading.

| | Milk-sugar genes, weak loop | Ripening egg, strong loop |
| --- | --- | --- |
| Changes over when | the signal passes a threshold | the signal passes a threshold |
| When the signal falls a little | stays on | stays on |
| When the signal is gone | goes off after some time | stays on |
| In the model | $q$ below 2 | $q$ above 2 |

Read the last row with care. The equation of this chapter has one box, and an egg has many. Only the *shape* is the same. Ferrell's model of it has a sharper bend, with the exponent 5 in the place of 2 [@ferrell2012].

::: example ex:f5-07-which-picture (How to read a new switch from three measurements)
A cell of an unknown kind is off without a signal and on in a strong one. You want to know which picture fits. Go down this tree.

*First question: does a single cell stand between?* If yes, at several strengths, it follows its signal, and you can stop. If no, go on.

*Second question: at a middle signal, do cells from "off" and cells from "on" differ, and do they still differ after a longer wait?* If no, the answer is sharp but has no memory. If yes, go on.

*Third question: take the signal away and wait for many times $1/g$. Is the cell still on?* If no, the loop is weak. If yes, it is strong, or the loss is so slow that you have not waited long enough.

The milk-sugar genes give: no, yes, no. The egg gives: no, yes, yes.
:::

## Why this matters outside the pond

Your body has some hundreds of kinds of cells, and nearly all of them have the same genes. A cell of the skin that divides gives cells of the skin. Many such states begin with a signal that is long gone. Biologists call the way to them [[cell-differentiation>]]. Loops in which proteins support their own making are one way to hold such a state. Marks on the DNA and on its packing are another, [[epigenetic-mark>]], and they are copied when the cell divides. In most cell types it is not settled how much each of the two carries. The model tells you what to do: cut the loop, wait, and see whether the cell forgets.

::: check chk:f5-07-soft-group
In the table of ten eggs, each egg has all of its MAPK on or none. Which share would a crushed group show at the strength 5? How would the row look for ten eggs with equal thresholds?
:::

::: check chk:f5-07-long-enough
A protein is lost with $g = 0.02$ per hour. A cell is still on 10 hours after the signal has gone. Is this a proof of a strong loop?
:::
