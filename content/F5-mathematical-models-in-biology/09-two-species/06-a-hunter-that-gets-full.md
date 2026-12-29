---
title: A hunter that gets full
---

Put a blindfold on a friend. Pin discs of sandpaper on a table and let your friend tap about with one finger. Each disc that is found is picked up and laid aside, and the tapping goes on. Crawford Holling reported this game in 1959: one minute of tapping at a time, with 4 discs on the table and up to 256 [@holling1959].

With few discs, twice as many discs give twice as many finds. With many, they do not. The hand is busy laying discs aside. The finds rise more and more slowly [@ginoux2018].

A lynx is in the same position. To chase, kill, eat and rest takes time, and in that time it catches no other hare. Our model has no such thing. In it, a lynx among a million hares eats a hundred times as much as among ten thousand.

## The time for a meal

::: derivation der:f5-09-full (What a hunter eats when a meal takes time)
Follow one unit of hunters for one year. A share $S$ of the year goes into the search, and the rest into meals. While it searches, a hunter finds prey at the rate $bx$, as before. So in the year it catches $b x S$ prey. Let each cost the time $h$. The two parts fill the year:
$$ S + h \cdot b x S = 1, \qquad \text{so} \qquad S = \frac{1}{1 + b h x}. $$
The catch in a year is therefore
$$ b x S = \frac{b x}{1 + b h x}. $$ {#eq:f5-09-catch}
:::

Check the two ends. When prey are few, $bhx$ is small beside 1, and the catch is $bx$: the old model. When prey are many, the 1 does not matter, and the catch is near $1/h$. A hunter cannot eat more than the number of meals that fit into its year. The curve has the form that Chapter 6, Binding and enzymes, finds for an enzyme that is busy with its substrate.

::: example ex:f5-09-meals (How much a full lynx eats)
Take a quarter of a year for $h$ in our units, and 0.04 for $b$ as before, so $b h = 0.01$. At $x = 100$ hares the old catch is $0.04 \times 100 = 4$, which in our units means 400 hares a year for one lynx. The new catch is $4/(1 + 0.01 \times 100) = 2$, or 200 hares. However many hares there are, the catch stays below $1/0.25 = 4$, or 400 hares. Panel (a) of @fig:f5-09-full-hunter draws both. (Made-up numbers.)
:::

::: figure fig:f5-09-full-hunter {fig=f5-09-full-hunter width=1 alt="Panel a: hares eaten by one lynx in a year against hares; a dashed straight line, and a solid curve that bends towards a dotted level at 400. Panel b: a run spirals in to a filled point at 100 hares and 20 lynx. Panel c: a run from inside and one from outside end on one thick loop round an open point."}
(a) Hares eaten by one lynx in a year, without meal times (dashed) and with them (solid). (b) A full hunter, and room for 200 hares: the run comes to rest. (c) Room for 400 hares: runs from inside and outside go to the same loop. Made-up numbers.
:::

## The prey have limits too

The second gap is the prey without end. Chapter 4, Limits to growth, has the cure: the growth per head falls as the numbers near a level $K$, the [[logistic-equation]]. Put this into the first model and leave out the meal times for the moment:

$$ \frac{dx}{dt} = a x \left( 1 - \frac{x}{K} \right) - b x y, \qquad \frac{dy}{dt} = d x y - c y. $$ {#eq:f5-09-limit}

The prey still rest at $x^* = c/d$, and the hunters now at $y^* = (a/b)(1 - x^*/K)$. What becomes of the conserved quantity? Take $V$ again, with $b y^*$ in place of $a$. The same algebra as in @prop:f5-09-conserved leaves one term over:

$$ \frac{dV}{dt} = -\frac{a d}{K} (x - x^*)^2. $$ {#eq:f5-09-downhill}

This is never above zero. So the run loses height in the bowl at every moment at which $x$ is not at $x^*$. It spirals in and comes to rest. However large $K$ is, as long as it is above $x^*$ and not without end, the endless rings are gone. The smallest crowding among the prey destroys what it is famous for.

## Both together

Now give the hunters their meal times as well. The two changes pull in opposite ways. Crowding calms the swing. A full hunter stirs it up: when prey are many, each hunter takes a smaller share of them, so the prey run away from their hunters for a time.

$$ \frac{dx}{dt} = a x \left( 1 - \frac{x}{K} \right) - \frac{b x y}{1 + b h x}, \qquad \frac{dy}{dt} = \frac{d \cdot x y}{1 + b h x} - c y. $$ {#eq:f5-09-both}

Which pull wins depends on $K$. Michael Rosenzweig and Robert MacArthur found a rule from the shape of the nullclines [@rosenzweig1963]. For our numbers the border is at $K = 300$. Here is what our own runs give; panels (b) and (c) of @fig:f5-09-full-hunter show the last two.

| Model | What a run does | Does it remember its start? |
| --- | --- | --- |
| simplest pair | goes round its own ring for ever | yes |
| prey with a limit, $K = 200$ | spirals in, with hare peaks 69, 55 and 52 round a rest at 50 | no |
| limit and full hunter, $K = 200$ | spirals in to 100 hares and 20 lynx | no |
| limit and full hunter, $K = 400$ | goes to one loop, hares 14.5 to 315 | no |

The last line is what the hares asked for: a [[limit-cycle]], a loop with a size of its own. After a hard winter the run finds its way back to it.

To raise $K$ is to feed the prey better. In this model that turns a calm pair into a wild one, in which the prey fall to 14.5. Rosenzweig called it the paradox of enrichment [@rosenzweig1971]. It is a result about models. Whether a lake or a forest does this has to be looked for, one by one.

## In glass

::: evidence ev:f5-09-flasks (Do hunter and prey swing when nothing else is there?)
*Question.* Can one hunter and one prey swing in a vessel with no change from outside?

*Method.* Georgii Gause kept *Paramecium aurelia*, a single cell that swims and eats, with a yeast as its food. Each day Gause set the growth of the yeast and the loss of *Paramecium* by hand, to $1.0$ and $0.45$ per day. So $a$ and $c$ were known before the run [@gause1935].

*Observation.* Hunter and prey were counted as they went. There was no second flask without the hunter in the report, so the test is the comparison with the equations.

*Result.* The hunters peaked at about day 1, day 8 and day 17, each time after the yeast. That is 8 days for a turn, read from the figure. The formula $2\pi/\sqrt{ac}$ gives 9.4 days, with nothing fitted.

*Rules out.* That swings always need weather, sickness or a third species.

*Open.* Three peaks cannot tell a neutral ring from a loop with its own size, or from a slow spiral.
:::

Another pair of Gause's went another way. *Didinium nasutum* swallows whole *Paramecium caudatum*. In a clear liquid it ate all of them and then starved. Swings came only when Gause put in fresh animals again and again [@gause1934]. A smooth equation can go down to a thousandth of an animal and rise again. A real population cannot. Chapter 12, Small numbers, takes this up.

Glass has done better since. In a study of 2020, plankton hunters and their algae swung for up to about 50 turns. At times they fell out of step, although nothing had changed outside, and then found the old rhythm again [@blasius2020]. That is how a limit cycle behaves with some noise, and a neutral ring does not.

::: check chk:f5-09-meal-time
With $b = 0.04$ and $h = 0.25$, at how many hares does a lynx catch half of its ceiling?
:::

::: check chk:f5-09-three-pushes
You kill half of the prey in three tanks. One returns to a fixed number. One returns to its old swing. One goes on with a swing of another size. Which of the models of this section fits each?
:::
