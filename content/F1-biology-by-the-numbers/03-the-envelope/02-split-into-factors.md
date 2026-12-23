---
title: Split into factors
---

The first move of an estimate is to split the quantity you want into a product of factors you can each guess. A good split turns one impossible question into several easy ones. You cannot guess the leaves on a tree in one go, but you can guess how many leaves sit on one twig, how many twigs on a branch, how many branches on a limb, and how many limbs on the tree. Multiply the four and you have the leaves. The art is to choose factors you have some feeling for, and to keep their number small.

Take the running example of this chapter: the number of leaves on a large tree in summer. Nobody has counted them, and nobody could without stripping the tree. But the tree is built in layers, and each layer multiplies the one below it.

$$ \text{leaves} = \frac{\text{leaves}}{\text{twig}} \times \frac{\text{twigs}}{\text{branch}} \times \frac{\text{branches}}{\text{limb}} \times \frac{\text{limbs}}{\text{tree}}. $$

Each factor on the right is a ratio you can picture: the leaves clustered on a single twig, the twigs that fan from a small branch, the branches that rise from a great limb, and the few limbs that leave the trunk. @fig:f1-03-factor-tree draws the split as a tree of its own, the quantity at the root and the guessable factors as branches.

::: figure fig:f1-03-factor-tree {fig=f1-03-factor-tree width=0.85 alt="A diagram shaped like a tree lying on its side. At the left root is the unknown, the leaves on a tree. It branches to the right into four factors written as ratios: leaves per twig, twigs per branch, branches per limb, and limbs per tree. A line under the four shows them multiplied together to give the root. Beside it, smaller, the piano example branches the same way: people, into households, into pianos, into tuners."}
Splitting the unknown into factors. The quantity you want sits at the root; the factors you can guess are the branches. Each is a ratio of one layer to the next, and their product rebuilds the whole. A good split has few factors, and each one is something you can picture and guess.
:::

Two rules make a split a good one. First, the factors should be things you can guess, not smaller mysteries. "Leaves per twig" is good, because you can imagine one twig and count in your head; "leaves per cubic metre of crown" is worse, because you have no feeling for it. Second, the units must chain so that everything cancels except the quantity you want. Leaves per twig, times twigs per branch, times branches per limb, times limbs per tree, leaves the unit "leaves per tree", which is what you asked for. If the units do not cancel to the right thing, the split is wrong, and you have caught the error before guessing a single number. This is the same check of units you met in Chapter 2, now guarding an estimate.

A split is not unique, and that is a strength. You could instead count the leaves by their total area, or the pianos by the money spent on tuning each year. A second, different split is the best way to check an estimate, as @sec:check-from-a-second-direction shows. For now, the task is to make one clean split and move on to the harder question: how to guess each factor honestly.

::: check chk:f1-03-name-factors
You want to estimate the number of blades of grass on a football pitch. Write a split into two or three factors that you could each guess, and check that their units chain to "blades per pitch".
:::

::: check chk:f1-03-bad-split
Why is "cells per kilogram of body, times kilograms of body" a better split for the cells in a body than "cells per organ, times organs", even though both have the right units?
:::
