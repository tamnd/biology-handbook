---
title: Making and losing at once
---

A growing cell of *Escherichia coli* makes proteins all the time, and it also loses them. Some are cut to pieces. The others are thinned out: when the cell grows and divides, its proteins are shared between two daughters. So a gene that has been switched on does not fill the cell for ever. The amount of its protein goes up and settles. The egrets on the field do the same. One equation holds for both, @eq:f5-03-make-lose. Here is what it says about the level at which $x$ settles, and about the time that this takes.

## The level at rest

At rest the number does not change, so the right side is zero. Then as much comes in as goes out:

$$ k = g\,x, \qquad x_\mathrm{rest} = \frac{k}{g}. $$ {#eq:f5-03-rest}

For the egrets this is 60 per hour over 0.5 per hour, 120 birds. Remember that $1/g$ is the mean stay. So the level at rest is *what comes in per hour times the hours that each one stays*.

At rest does not mean that nothing happens. In each hour 60 birds arrive and 60 leave. Volume A2 calls a body that holds its inner state by such a balance of flows an example of [[homeostasis>]].

::: example ex:f5-03-red-cells (How many red cells does your body make in a second?)
A reference person has about $x = 2.5 \times 10^{13}$ red blood cells [@senderfuchs2016]. Each lives about 120 days, so the mean stay is $\tau = \qty{120}{d}$. The number is at rest, so as many are made as are lost. From $x = k\,\tau$ follows $k = x/\tau$. This is about 2.4 million new cells in each second.
:::

## The way to the level

How does the number come to its level? Measure from the level and not from zero. Let $y$ be the distance to the level at rest, $y = x - k/g$. On the empty field, $y = -120$: there are 120 birds too few.

::: derivation der:f5-03-to-rest (The way to the level at rest) {lean="none: the steps are written out here; the proposition below has the part that Lean will check"}
*Step 1. Rewrite the equation for the distance.* The level $k/g$ is a constant, so $y$ and $x$ change at the same rate. Put $x = y + k/g$ into the right side:
$$ \frac{dy}{dt} = k - g\left(y + \frac{k}{g}\right) = k - g\,y - k = -g\,y. $$
The constant flow has gone. The distance decays by equal shares, like caffeine.

*Step 2. Show that no other curve is possible.* Take any solution $y$ and look at the product $y\,e^{g t}$. Its derivative is $-g\,y\,e^{g t} + g\,y\,e^{g t} = 0$. So the product never changes. At $t = 0$ it is $y_0$. Then $y = y_0\,e^{-g t}$ at every time, also when $y$ is negative or zero.

*Step 3. Go back to the number.* With $y_0 = x_0 - k/g$:
$$ x(t) = \frac{k}{g} + \left(x_0 - \frac{k}{g}\right) e^{-g t}. $$ {#eq:f5-03-rise}
:::

In words: *the number goes to its level, and the distance that is left is halved again and again, each time in the same time, $\ln 2 / g$.* For the egrets the time is 1.4 hours. From the empty field there are 60 birds after 1.4 hours, 90 after 2.8 hours and 105 after 4.2 hours.

::: mechanism mech:f5-03-filling (How a number finds its level)
@fig:f5-03-filling-strip shows the same four moments.

1. *The field is empty.* Birds arrive at 60 per hour, and none leaves. The number grows at full speed.
2. *Some birds are there.* As many arrive as before. But now, with 60 birds, 30 leave in each hour. The number grows at half the speed.
3. *More birds are there.* With 90 birds, 45 leave in each hour. The number grows at a quarter of the first speed.
4. *The flows are equal.* Near 120 birds, 60 leave in each hour. As many go as come, and the number stays.

::: figure fig:f5-03-filling-strip {fig=f5-03-filling-strip width=1 alt="Four panels of a water field with egrets, where one drawn bird stands for ten. In each panel an arrow of the same width comes in from the left, marked 60. Panel a, no birds and no arrow out. Panel b, 6 birds and a thin arrow out marked 30. Panel c, 9 birds and a wider arrow out marked 45. Panel d, 12 birds and an arrow out as wide as the arrow in, marked 60."}
A number finds its level. Each drawn bird stands for ten, and the width of an arrow for the flow in birds per hour.
:::
:::

Now look at what the time does not depend on. The time $\ln 2/g$ has no $k$ in it. That settles the first question of your prediction. On Tuesday twice as many birds arrive, the level at rest is 240 instead of 120, and the number needs *the same time* to come half of the way. @fig:f5-03-rise-to-rest compares this with a double loss.

::: figure fig:f5-03-rise-to-rest {fig=f5-03-rise-to-rest width=1 alt="Two graphs of birds against hours. Panel a: short slope marks, rising below 120 and falling above it, and three solid curves from 0, 60 and 200 that all run to a dashed line at 120. Panel b: three curves from zero, solid to 120, dashed to 240 for double arrivals and dotted to 60 for double departures. An open ring marks half of each level: at 1.4 hours on the first two curves and at 0.7 hours on the third."}
The way to rest. (a) Each short mark has the slope that the equation gives at its place. The curves follow the marks, from any start, to 120 birds. (b) Double arrivals double the level and leave the time as it is. Double departures halve the level and also the time. The rings mark half of each level.
:::

*The rate of loss sets the pace.* A cell that needs a quick answer uses a molecule that it both makes and breaks down fast, and it pays for that with work.

## The model and its limits

::: model mod:f5-03-make-lose (Constant making and loss for each one) {lean="none: the assumptions are about living things; the mathematics is in the proposition below"}
*Assumptions.* Things come in at a rate $k$ that does not depend on how many are there and does not change in time. Each thing that is there has the same rate of loss $g$, at any age and in any crowd. The number is large enough to be treated as smooth.

*Equation.* It is $dx/dt = k - g\,x$, with the level at rest $k/g$ and the mean stay $\tau = 1/g$.

*Where it fails.* It fails when the number that is there changes the flow in, as in a cell that slows the making of a protein when there is enough of it (Chapter 7, Switches). It fails when things are lost at a certain age: most red blood cells are lost when they are old [@cohen2008]. And it fails for small numbers, where chance decides (Chapter 12, Small numbers).
:::

A model with numbers of birds or molecules must never give a negative number. For this model we can prove that it does not.

::: proposition prop:f5-03-never-negative (The number never goes below zero)
Let $k$ be zero or more, let $g$ be above zero, and let $x_0$ be zero or more. Then the solution of $dx/dt = k - g\,x$ with $x(0) = x_0$ is zero or more at every time $t \ge 0$.
:::

::: proof
By @der:f5-03-to-rest there is one solution, the one in @eq:f5-03-rise. Sort its terms by $x_0$ and $k$:
$$ x(t) = x_0\,e^{-g t} + \frac{k}{g}\left(1 - e^{-g t}\right). $$
For $t \ge 0$ the exponential $e^{-g t}$ lies between 0 and 1, because $g$ is above zero. So neither $e^{-g t}$ nor $1 - e^{-g t}$ is negative. The numbers $x_0$ and $k/g$ are not negative by assumption. Each term is a product of two numbers that are not negative, so the sum is not negative.
:::

The first term counts those that were there at the start and are left. The second counts those that came later and are still there. With $k = 0$ pure decay is left. With $x_0 = k/g$ the exponentials cancel, and the number stays at its level.

## Does a real cell do this?

::: evidence ev:f5-03-one-cell-cycle (Does a protein rise to its level as the equation says?)
*Question.* When a gene is switched on, does the amount of its protein in each cell follow @eq:f5-03-rise with a loss by growth only?

*Method.* Nitzan Rosenfeld, Michael Elowitz and Uri Alon used cells of *Escherichia coli* with a gene for a green shining protein that the cell hardly breaks down. They switched the gene on and measured light and cell density every few minutes. The loss is only the thinning by growth, so $g$ is $\ln 2$ over the doubling time of the cells, and nothing is left to adjust [@rosenfeld2002].

*Control.* The authors also built a gene that is held back by its own product. With a chemical they could cut this feedback.

*Result.* The light in each cell rose to half of its final level in about one doubling time, as the equation says. With the feedback it took about a fifth of a doubling time, and without it again as long as for the simple gene.

*Rules out.* The result rules out that the time of the rise is set by the strength of the making.

*Open.* The light is the mean of a great many cells. Single cells differ, a question of Chapter 12.
:::

::: check chk:f5-03-rest-by-hand
A clinic sees 30 people arrive per hour, and each stays for 40 minutes on average. How many people are in the clinic at rest?
:::
