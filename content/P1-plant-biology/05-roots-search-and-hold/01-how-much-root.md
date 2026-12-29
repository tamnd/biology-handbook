---
title: How much root
---

Take a carrot and a spring onion from the kitchen, both with their lower ends still on. The carrot is one thick root that gets thinner downwards, with fine threads out of its sides. The spring onion has no main root. A brush of white threads, all about equally thick, comes out of the flat base of the bulb.

These are the two common plans. In the first, the root that came out of the seed stays the main one, and side roots branch from it. This is a *tap root*. The bean has one, and so have the carrot, the mango and the oak. In the second, the root from the seed soon falls behind. New roots come out of the base of the stem, one after the other, and make a tuft. Rice, wheat, maize, bamboo and all other grasses do it this way.

In rice the new roots come from the nodes at the foot of the stem, 5 to 25 at each node [@yoshida1981]. So a rice plant that is set too low in the mud, or whose old roots have died, makes a new set from the stem. Look again at @fig:p1-05-opening-plate: the bean hangs on one anchor, and the rice on a brush.

## Measuring what nobody sees

To count roots you must get them out whole. Wash the soil away with a soft stream of water, over a sieve. Lay the roots in a flat dish, and measure. For one large plant this is weeks of work, and the finest threads still break.

Shouichi Yoshida, in a textbook on rice, gives the result for a rice plant that grows by itself in a box of soil. When its flowers come out, it has two to three *kilometres* of root [@yoshida1981]. In a dry field with a full crop there are 15 to \qty{34}{km} of root under each square metre. That square is the top of a small table.

And the rye plant of Dittmer? In rounded numbers it had 14 million roots with a length of about \qty{620}{km}. If you laid them end to end, they would reach most of the way from Hà Nội to Huế by road [@hamburgroots]. The surface of the roots was about 235 square metres, and on them stood 14 thousand million hairs with another 400 square metres [@dittmer1937; @marin2021]. So one grass had more surface under the ground than two tennis courts. It is one plant, in a box with nobody beside it. In a field, plants share the soil, and each has much less.

::: example ex:p1-05-rye-per-day (How fast did the rye plant make its roots?)
The plant was four months old, which is about 120 days. On a mean day it added $620/120 = 5.2$ kilometres of root. That sounds like a machine. Now share it out. There were 14 million roots in the end, and \qty{5.2}{km} is 5.2 million millimetres: $5.2/14 = 0.37$. So a gain of about a third of a millimetre a day for each root would be enough. That is slow. A great length came out of a great number of slow tips.

*What the sum leaves out.* On the first day there was one root, and at the end there were 14 million. The true gain was small at first and much more than 5.2 kilometres a day at the end.
:::

## Why so thin?

A rice plant could make one root as thick as a thumb from the same material. It makes kilometres of thread. The reason is that a root takes in water and minerals through its surface, while the material that it costs goes with its volume. You know this from cells: a small cell has more surface for each bit of volume, a larger [[surface-to-volume-ratio]]. Here is the rule for roots.

::: proposition prop:p1-05-thin-roots (Thinner roots, more surface)
Let a volume $V$ of root, above 0, be made into cylinders that all have the radius $r$, above 0. Leave out the ends of the cylinders. Then their side surface is $2V/r$. So half the radius gives twice the surface.
:::

::: proof
Let $L$ be the length of all cylinders together. Their volume is $V = \pi r^2 L$, so $L = V/(\pi r^2)$. The side of a cylinder unrolls to a strip that is $2\pi r$ wide. The side surface of all is $2\pi r L = 2\pi r V/(\pi r^2) = 2V/r$. With $r/2$ in place of $r$ this is $4V/r$, which is twice as much.
:::

@fig:p1-05-thin-roots shows the rule with three bundles. Each holds the same amount of root.

::: figure fig:p1-05-thin-roots {fig=p1-05-thin-roots width=1 alt="Three groups of cylinders of one length, all with the same total volume. Left: one thick cylinder with radius r and surface S. Middle: four cylinders with half the radius and the surface 2S. Right: sixteen cylinders with a quarter of the radius and the surface 4S. Below each group its cut ends are drawn."}
The same volume of root, three times. From left to right the radius is halved, and the surface is doubled. To keep the volume at the same length, one root must become four, and four must become sixteen.
:::

::: example ex:p1-05-gram-of-rice-root (One gram of rice root)
One gram of dry rice root is, on average, a thread of 300 metres that is \qty{0.2}{mm} wide [@yoshida1981]. How large is its surface?

The volume is $\pi \times (0.0001)^2 \times 300 = 9.4 \times 10^{-6}$ cubic metres, or 9.4 cubic centimetres. The gram of dry matter was about ten grams when it was fresh, and most of that was water.

The rule gives the surface: $2 \times 9.4 \times 10^{-6}/0.0001 = 0.19$ square metres. That is three sheets of A4 paper.

Now make *one* root as thick as a pencil, with a radius of \qty{3.5}{mm}, from the same 9.4 cubic centimetres. Its surface is $2 \times 9.4 \times 10^{-6}/0.0035 = 0.0054$ square metres, less than a tenth of one sheet. The thread has $0.0035/0.0001 = 35$ times as much.
:::

## Then why not thinner still?

A thread has its price. It dries out soon, it tears, and it is eaten. It has room for only a few narrow water pipes, so it cannot carry much over a long way. Most plants have both. In rice the main roots are up to a millimetre wide. Their branches get thinner from order to order, down to \qty{0.04}{mm} [@yoshida1981]. The thick ones hold and carry, and the thin ones take in.

All this costs sugar. In a rice seedling about a fifth of the dry mass is root, and when the plant flowers it is about a tenth [@yoshida1981]. The leaves pay for each millimetre. What the plant gets for it is contact with new soil.

::: check chk:p1-05-tap-or-tuft
You pull up two weeds. One leaves a hole like a finger in the ground, and the other tears off a whole lid of soil. Which of the two is more likely to be a grass, and why?
:::

::: check chk:p1-05-half-the-width
A plant makes its new roots \qty{0.1}{mm} wide in place of \qty{0.3}{mm}, from the same volume of tissue. How many times the surface do they have? How many times the length?
:::
