---
title: Few large or many small
---

In April a female pike (*Esox lucius*) swims into flooded grass at the edge of the Baltic Sea. The fish rolls on its side, and its eggs stick to the stems. Each egg is a small yellow ball. Nobody will guard them. Some pike of the same shore make eggs that are twice as heavy as those of others [@leggieri2026].

Suppose that a fish has a fixed amount of food to put into eggs. It can make many small ones or fewer large ones. Which is better? A small young starts life with little food in store, and most small ones die. But there are more of them.

## A table first

Take an example with made-up numbers. A fish has 1,000 units of energy for eggs. A young of 5 units never lives. Above 8 units the chance to live rises, first fast and then more slowly.

| Units in one young | Number of young | Chance to live | Young that live |
| --- | --- | --- | --- |
| 5 | 200 | 0 | 0 |
| 10 | 100 | 0.09 | 9 |
| 15 | 66.7 | 0.25 | 16.7 |
| 20 | 50 | 0.36 | 18 |
| 25 | 40 | 0.44 | 17.6 |
| 30 | 33.3 | 0.49 | 16.3 |

Check the row for 20 units: $1000/20 = 50$ young, and $50 \times 0.36 = 18$ live. The best row is neither the first nor the last. With the smallest young you lose nearly all of them. With large young you have too few, and each extra unit adds less and less to the chance to live.

## The same thing on a graph

Christopher Smith and Stephen Fretwell drew this in 1974 [@smith1974]. Write $E$ for the energy that the parent has for young, $s$ for the energy in one young, and $p$ for the chance that a young of this size lives. The number of young that live is then

$$ \frac{E}{s}\,p = E \times \frac{p}{s}. $$

The energy $E$ is fixed. So the best size is the one with the largest ratio of $p$ to $s$, which is the chance to live for each unit of energy. On a graph of $p$ against $s$, as in @fig:l1-05-egg-size, this ratio is the slope of a line from the origin to a point of the curve.

::: figure fig:l1-05-egg-size {fig=l1-05-egg-size width=1 alt="Two panels over the energy in one young, from 0 to 40 units. Panel a: the curve of the chance to live is zero up to 8 units, then rises and bends over towards 0.6. A dashed line from the origin touches it near 20 units. Panel b: the number of young that live out of 1,000 units rises from zero at 8 units to a top of 18 at 20 units and falls slowly to about 14 at 40 units."}
The best size of one young, in an example with made-up numbers. (a) Turn a line around the origin and lower it until it touches the curve. The point of touch has the largest chance to live for each unit. (b) The number of young that live has its top at the same size. The top is flat: sizes near the best one do almost as well.
:::

Put a ruler on panel (a), with one end at the origin, and turn it down from the vertical until it first touches the curve. This is the whole model.

It says two things that you can check. The first is a limit. If the curve were a straight line from the origin, each unit would bring the same chance wherever it goes, and the size would not matter. The second is a surprise: the best size does not depend on $E$. A large fish with 2,000 units should have twice as many eggs of the same size: $2000/20 = 100$ young, of which 36 live.

The model assumes that a young of a given size has the same chance whoever its mother is and however many brothers and sisters lie beside it. It says nothing about a warm or a cold spring, or about parents that feed their young. If larger mothers have larger eggs, one of its assumptions fails.

::: evidence ev:l1-05-pike-eggs (Is a larger egg always better?)
*Question.* Do larger pike eggs live better, and is this true in warm water as in cold?

*Method.* Leggieri and co-workers took eggs from pike of the Baltic Sea. They divided the eggs of each of 75 families over water at 6.4, 10.1, 13.6 and 17.6 °C. The eggs had a dry mass from 1.5 to 3.2 mg [@leggieri2026].

*Control.* Each family is present at each temperature, so a difference between temperatures cannot come from different mothers. Egg size was not changed by the researchers. They compared families that had large or small eggs by nature.

*Result.* At 6.4 °C the larger eggs lived better. The advantage was smaller at each step up in temperature, and at 17.6 °C it was gone. The slopes of the effect were 1.10, 0.74, 0.37 and 0.01, with standard errors of about 0.4 to 0.5.

*Rules out.* It rules out one curve of chance against size for all conditions. The curve depends on the water, so the best size does too.

*Open.* This is one population, in a laboratory, and only at the start of life. Mothers with large eggs may also differ in other things.
:::

One group did change the size of eggs in a stream. Einum and Fleming did it in a wild population of Atlantic salmon. As the abstract of their paper reports, middle sizes gave the mother the most surviving young, and the best size was close to the mean size of the population [@einum2000]. The young did better with larger eggs than that. What is best for one young and what is best for its mother need not agree. Volume D4 meets this conflict again in the placenta ([[parent-offspring-conflict>]]).

::: check chk:l1-05-flat-top
In the table, how many living young does the fish lose if its young have 15 units, or 25, and not 20? What does this say about how much egg size can vary in nature without much harm?
:::

::: check chk:l1-05-cold-spring
In a cold spring the chance to live of small young falls, and that of large young stays as it was. In which direction does the best size move? Use the ruler on panel (a) of @fig:l1-05-egg-size.
:::
