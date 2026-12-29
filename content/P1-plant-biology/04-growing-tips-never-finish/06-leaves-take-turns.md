---
title: Leaves take turns
---

Hold a straight upright shoot in front of you and look down on it from above, along the stem. In a rice plant all leaves stand in two rows, left and right. In basil you see a cross: the leaves come in pairs, and each pair stands across the one below. On a twig of an oak or a mango it looks like a mess at first. Tie a thread to the stalk of one leaf, and lead it to the next higher one, and the next. The thread runs round the stem in a spiral with nearly equal steps.

The order of leaves on a stem has a name, [[phyllotaxis>]], and Volume P5 gives a chapter to the way it comes about. Here you learn to read it. All you need is the turn from one leaf to the next, seen from above, as a part of a full circle. @fig:p1-04-leaf-orders shows four orders.

::: figure fig:p1-04-leaf-orders {fig=p1-04-leaf-orders width=1 alt="Four plans of a shoot seen from above, with the oldest leaf outermost. Panel a: half a turn, leaves 1 to 6 in two rows on the left and the right, as in rice. Panel b: pairs of leaves that cross, three pairs, as in basil. Panel c: two fifths of a turn, leaves 1 to 6, with leaf 6 on the same line as leaf 1, as in oak. Panel d: three eighths of a turn, leaves 1 to 9, with leaf 9 on the same line as leaf 1, as in poplar. In c and d a thin spiral with a dot for each leaf runs in the middle."}
Four orders of leaves, seen from above. The numbers give the order in which the leaves arose, and the oldest leaf is outermost. In (c) and (d) the thin spiral in the middle goes from leaf to leaf, with a dot for each. This is a drawing with exact angles. Real leaves miss them by some degrees.
:::

If the turn is one half, leaf 3 stands over leaf 1. If it is one third, as in many twigs of beech and hazel, leaf 4 stands over leaf 1. Oak, apple and cherry come near two fifths, and poplar and pear near three eighths [@okabe2015]. Which leaf stands over the first one there? It is quicker to prove it once than to draw it each time.

::: proposition prop:p1-04-rational-turn (Which leaf stands over which)
Let $p$ and $q$ be whole numbers with $q > 0$, and let the fraction $p/q$ be in lowest terms. If each new leaf stands $p/q$ of a turn from the one before it, always round the same way, then leaf $n + q$ stands over leaf $n$, and no leaf between the two does.
:::

::: proof
From leaf $n$ to leaf $n + k$ there are $k$ steps, and together they make $k \times p/q$ turns. The later leaf stands over the earlier one exactly when this is a whole number of turns. For $k = q$ it is $p$ turns, a whole number, so leaf $n + q$ stands over leaf $n$.

Now let $k$ be one of the numbers $1, 2, \dots, q - 1$ and suppose that $kp/q$ is whole. Then $q$ divides $kp$. Since $p$ and $q$ have no common factor, $q$ must divide $k$. But $k$ is smaller than $q$ and larger than zero, so that cannot be. No leaf between the two stands over leaf $n$.
:::

::: example ex:p1-04-oak-and-poplar (An oak twig and a poplar twig)
In oak the turn is near $2/5$ of a circle, which is $360 \times 2/5 = 144$ degrees. By the proposition with $q = 5$, leaf 6 stands over leaf 1. The thread from 1 to 6 has gone round the stem $5 \times 2/5 = 2$ times.

In poplar the turn is near $3/8$, which is $360 \times 3/8 = 135$ degrees. Leaf 9 stands over leaf 1, after $8 \times 3/8 = 3$ rounds.
:::

## The angle is measured, and it wobbles

The stem of a twig twists a little, and leaves turn on their stalks to the light. So look at the place where the stalk is attached, and not at the blade. In thale cress the angles between organs that follow each other were measured on many stems. Their mean was \ang{136} [@landrein2015]. Single angles lay to both sides of it, and in some plants two organs had even changed places in the order.

Look at the angles of the usual spiral orders in one row: \ang{144} for 2/5, \ang{135} for 3/8, \ang{138.5} for 5/13. They come close to one angle that is no simple fraction, and the next section starts from it.

What is such an order good for? The first idea is light, for leaves right above each other shade each other. But a leaf stalk can bend, internodes can be long, and light comes from the side as well. Grasses with two rows do well in full sun. How much the exact angle matters to a plant is not known.

## How a new leaf finds its place

At the dome nobody measures angles. In the nineteenth century the botanist Wilhelm Hofmeister saw that each new leaf begins in the widest gap that the last ones leave free. More than a century later Stéphane Douady and Yves Couder built a model of that. Each young leaf holds off new ones near it, and the effect gets weaker with distance. From this one rule come two rows, crossed pairs and spirals, and which one comes depends on how large the held-off area is next to the size of the dome [@douady1992; @yonekura2019].

In the plant the holding off is done with [[auxin>]], and Volume P5 tells how.

::: check chk:p1-04-four-elevenths
In a plant each leaf stands 4/11 of a turn from the last one. Which leaf is the first to stand over leaf 3? How many times has the thread gone round the stem?
:::
