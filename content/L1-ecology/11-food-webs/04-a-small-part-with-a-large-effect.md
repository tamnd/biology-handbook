---
title: A small part with a large effect
---

In an arch of stones the one in the middle, at the top, is set last. It is no larger than its neighbours. Take it out, and the arch falls. Builders call it the keystone.

In 1969 Paine used this word for the sea star, and it stuck. Soon it was in use for so many animals and plants that it said no more than "important". So in 1996 ten ecologists, Paine among them, wrote down what it should mean [@power1996].

## Two questions, not one

Their first step was to split "important" into two questions.

1. What does the place lose when the species goes?
2. How much of the species was there?

If you take away most of what lives on a rock, it is no surprise that the rock looks different. It is a surprise if you take away a fiftieth of it.

Here is an example with made-up numbers. On three shores we remove one species and count what is left of the others. The share is the share of the weight of all living things.

| Species removed | Its share of the weight | Species before | Species after | Lost | Lost for each unit of its share |
| --- | --- | --- | --- | --- | --- |
| A, a large mussel | 0.5 | 20 | 10 | 0.5 | $0.5 / 0.5 = 1$ |
| B, a sea star | 0.02 | 20 | 10 | 0.5 | $0.5 / 0.02 = 25$ |
| C, a rare snail | 0.02 | 20 | 19.6 | 0.02 | $0.02 / 0.02 = 1$ |

A and B have the same effect. B and C have the same weight. Only B does much with little. The last column shows it at a glance.

## The importance of a species

Now the last column as a formula. Let $t_N$ be the value of the thing you care about with the species, for example the number of species. Let $t_D$ be the value after it is taken out. Let $p$ be its share of the weight of all living things before. The community importance is

$$I = \frac{t_N - t_D}{t_N} \cdot \frac{1}{p}.$$

The first factor is the lost share, and the second one asks how little of the species did it. All parts are plain numbers, so $I$ has no unit.

::: example ex:l1-11-importance-of-the-star (A number for the sea star)
On the strip at Mukkaw Bay 15 species became 8. The lost share is $(15 - 8)/15 = 0.47$.

How much of the weight on the rock was sea star? The paper does not say. *Suppose* it was 0.02. Then $I = 0.47 \times 1/0.02 = 23$.

With a share of 0.1 it would be 4.7. The first factor is measured and the second is our guess, so do not quote the 23.
:::

Try three limits.

- If the species does nothing, $t_D = t_N$ and $I = 0$.
- If its effect is in line with its share, $I = 1$, as for A in the table.
- If the value *rises* when the species goes, $I$ is negative. A weed that keeps others out has $I$ below zero.

::: definition def:l1-11-keystone-species (Keystone species) {concept=keystone-species lean="none: 'large' has no fixed bound"}
A **keystone species** is a species whose effect on its community or ecosystem is large, and is also much larger than its share of the living weight would let you expect.
:::

Both halves count, as @fig:l1-11-keystone-plot shows. A tree that makes up most of a forest has a large effect, but it is also most of what is there. Ecologists call such a species a *dominant* species. A rare snail whose loss nobody notices is neither.

::: figure fig:l1-11-keystone-plot {fig=l1-11-keystone-plot width=1 alt="A graph with the share of the living weight along the bottom, from 0.001 to 1 in steps of ten, and the effect of taking a species out up the side. A curve marks where both are equal. Upper left: keystone. Upper right: dominant. Dots: A at 0.5 and 0.5 on the curve, B at 0.02 and 0.5 far above it, C at 0.02 and 0.02 on it, D at 0.4 and 0.1 below it."}
Where a species stands when you ask both questions. On the curve the effect equals the share. The dots are the made-up species of the table and a fourth one, D, that is common and does little. After an idea of Power and others [@power1996].
:::

## Not only hunters

The first keystones were hunters: the sea star, and the sea otter, whom you meet soon. This has left the idea that a keystone must be a hunter at the top. The ten ecologists disagreed. They named beavers, which cut trees and turn a stream into a pond. They named fig trees in some warm woodlands, whose fruit feeds many birds and mammals.

*Pisaster* is one on a rock in the surf and may be none in a quiet bay some tens of metres away. So "is this species a keystone?" is half a question. The other half is "where, and for what?"

## Why the number is so rare

Few species have a measured $I$. One value needs a removal, a control, enough time and enough repeats. For a sea star this takes years and a crowbar. For an elephant nobody should do it. So most keystones got the name from a comparison of places. Such evidence is weaker. Take the name as a claim that needs its numbers.

The formula also takes one number for "the community". Count species, and the sea star comes out high. Count the weight of all living things, and the shore without it may weigh more, since a thick bed of mussels is heavy. The same animal has then two values of $I$, one above zero and one below.

::: check chk:l1-11-work-out-i
A bird makes up 0.001 of the living weight in a wood. In a fenced part without the bird, the number of plant species falls from 40 to 34. Work out $I$. What else do you need before you call the bird a keystone?
:::

::: check chk:l1-11-everything-is-key
A poster says: "Protect the bee, the frog, the oak and the earthworm, all keystone species of our park." Which question would you ask the makers for each of the four?
:::

The seaweed on the rock was not eaten by the sea star, and it vanished with it. Such effects have a name and a rule for their sign. A pond with fish shows both.
