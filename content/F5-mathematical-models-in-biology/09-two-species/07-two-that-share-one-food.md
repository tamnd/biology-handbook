---
title: Two that share one food
---

Take a drop from an old vase and look at it under a microscope. Something like the sole of a slipper swims through the light, turns on its long axis, and bumps into things. That is *Paramecium*, one cell, near the limit of what an eye can see. There are several kinds. Two of them, the large *P. caudatum* and the small *P. aurelia*, eat the same bacteria.

Neither eats the other. But what one eats, the other cannot have. Gause asked what comes of that. @fig:f5-09-paramecium has the counts.

::: evidence ev:f5-09-paramecium (Can two kinds live on one food?)
*Question.* Two kinds that live on the same food share one tube. Do both stay?

*Method.* Gause put both into tubes with 5 cubic centimetres of salt water. New water with a fixed ration of bacteria came every day. Each day a tenth of the liquid was taken out and its cells were counted, for 25 days [@gause1934].

*Control.* Other tubes, with the same food and the same care, held one kind only.

*Result.* Separate, each kind rose and levelled off. Over days 16 to 25 the samples held 528 *P. aurelia* or 201 *P. caudatum* on average. Together, *P. aurelia* held 341. *P. caudatum* rose to 124 by day 8 and then sank; its mean for days 16 to 25 was 38 [@muhlbauer2020].

*Rules out.* That two kinds on one food do not touch each other as long as they do not fight.

*Open.* After 25 days some *P. caudatum* were left. And with other bacteria and without their waste, *P. caudatum* had the advantage [@gause1934].
:::

::: figure fig:f5-09-paramecium {fig=f5-09-paramecium width=1 alt="Cells in a sample on days 0 to 25. Panel a, P. aurelia: filled dots for separate tubes climb to about 530, open circles for shared tubes to about 340. Panel b, P. caudatum: filled dots level off near 200, open circles rise to 124 on day 8 and fall to 20 to 40. Solid and dashed curves follow the dots and circles."}
(a) *P. aurelia* and (b) *P. caudatum*, separate (filled dots) and together (open circles). The lines are the equations of this section with fitted numbers. Data from [@gause1934].
:::

## Sharing in an equation

Begin with each kind for itself. Each follows the logistic equation, with a rate $r$ and a level $K$. Now let them share. For *P. aurelia*, with the number $x$, each *P. caudatum* takes up as much room as $\alpha$ of its own kind. So replace the crowd $x$ by $x + \alpha y$, and do the same on the other side with $\beta$:

$$ \frac{dx}{dt} = r_1 x \left( 1 - \frac{x + \alpha y}{K_1} \right), \qquad \frac{dy}{dt} = r_2 y \left( 1 - \frac{y + \beta x}{K_2} \right). $$ {#eq:f5-09-competition}

These are the equations of [[lotka-volterra-competition>|Lotka and Volterra for competition]]. Try them by hand before you go on. Take rounded numbers: $K_1 = 540$, $K_2 = 200$, $\alpha = 2.4$ and $\beta = 0.40$.

| Cells $x$, $y$ | Crowd felt by $x$: $x + 2.4 y$ | Room for $x$ | Crowd felt by $y$: $y + 0.4 x$ | Room for $y$ |
| --- | --- | --- | --- | --- |
| 100, 50 | 220 | 320 | 90 | 110 |
| 300, 100 | 540 | 0 | 220 | $-20$ |
| 340, 40 | 436 | 104 | 176 | 24 |
| 530, 4 | 540 | 0 | 216 | $-16$ |

When there is room, a kind grows; when the room is below zero, it shrinks. In the second line $x$ stands still while $y$ shrinks. That makes room for $x$, and so on, until $y$ is gone.

## Who can come in?

There is a short way to the end of the story. Let one kind have the tube for itself until it rests. Then drop in a few cells of the other. Can they grow?

- *P. aurelia* comes into a tube with 200 *P. caudatum*. The crowd that it feels is $2.4 \times 200 = 480$, below its 540. It can grow.
- *P. caudatum* comes into a tube with 540 *P. aurelia*. The crowd that it feels is $0.4 \times 540 = 216$, above its 200. It cannot.

So the model lets *P. aurelia* win from every start. In letters: $x$ can come in when $\alpha K_2 < K_1$, and $y$ when $\beta K_1 < K_2$. If both hold, each can come back when it is rare, and both stay. Multiply the two: both together need $\alpha \beta < 1$. So each kind must be harder on itself than on the other, taken over both.

::: example ex:f5-09-exchange (How many small cells make a large one?)
Our fit to Gause's counts gives $\alpha = 2.36$ and $\beta = 0.39$. The first says that one *P. caudatum* takes the room of 2.36 *P. aurelia*. If only food counts, the second should be the reverse of the first: $1/2.36 = 0.42$. That is near 0.39.

Gause also measured the cells. One *P. aurelia* has 0.39 of the volume of a *P. caudatum* [@gause1934]. So the two share as if food went by size, and $\alpha \beta = 2.36 \times 0.39 = 0.92$ leaves almost no space for both to stay.
:::

That two kinds with the same needs cannot both stay for ever is often called Gause's principle. Gause himself wrote that nature has many [[ecological-niche>|niches]], ways of living with other conditions, where now one kind and now another has the advantage [@gause1934]. Volume L2 follows that thought into the field.

Look at the faults of the fit too. At day 25 the equations give 390 *P. aurelia* and 61 *P. caudatum*, and Gause counted 350 and 20. The typical miss is 31 cells. Gause saw the reason: $\alpha$ and $\beta$ are not fixed.

::: check chk:f5-09-both-stay
Two beetles in flour have $K_1 = 100$, $K_2 = 80$, $\alpha = 0.5$ and $\beta = 0.5$. Can each come in when the other is at rest? What happens to the pair?
:::

::: check chk:f5-09-plus-and-minus
In the model of hunter and prey the two influences have the signs plus and minus. Which signs do they have in @eq:f5-09-competition? What does that say about swings?
:::
