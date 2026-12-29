---
title: When the dish fills
---

Put ten fronds of duckweed in a dish of pond water. A frond is the small green disc that floats, leaf and stem in one. Within a few days a second disc pushes out of its side, breaks off and floats away as a plant of its own. No seed is needed. In laboratories, 39 strains of duckweed grew at rates between 0.15 and 0.52 per day [@ziegler2015]. We take a middle value: each frond makes, on average, 0.4 new fronds per day when it has room.

By the rule of the last chapter the ten fronds would be 546 after ten days and nearly 30,000 after twenty. Your dish is small. It has room for about 200 fronds in one layer. So the old rule must break, and the question is how.

## A rule for a crowded dish

Think of the dish as 200 places. A frond buds at any time, but a bud needs a free place to grow out. With 10 fronds in the dish, 190 of 200 places are free, a share of 0.95. With 100 fronds half of the places are free. With all 200 taken, no bud finds a place.

The simplest rule that says this has one line. *Each frond makes 0.4 new fronds per day, times the share of places that is still free.* Follow it with steps of one day, as in Chapter 2. Cover the lower rows and fill them in yourself.

| Day | Fronds | Free share | New per frond in the day | New fronds in the day |
|---|---|---|---|---|
| 0 | 10 | 0.950 | 0.380 | 3.8 |
| 1 | 13.8 | 0.931 | 0.372 | 5.1 |
| 2 | 18.9 | 0.905 | 0.362 | 6.9 |
| 3 | 25.8 | 0.871 | 0.348 | 9.0 |
| 4 | 34.8 | 0.826 | 0.330 | 11.5 |

Read the last two columns together. Each frond does a little worse each day. The dish as a whole does better, because there are more mothers. Two things pull in opposite directions, and the whole chapter is about their contest. @fig:f5-04-dish-strip shows how it goes on.

::: figure fig:f5-04-dish-strip {fig=f5-04-dish-strip width=1 alt="Four round dishes in a row, filled with small green discs, with numbers under each. Dish 1: 10 fronds, free 0.95, each 0.38, dish 3.8. Dish 2: 60 fronds, free 0.70, each 0.28, dish 16.8. Dish 3: 140 fronds, free 0.30, each 0.12, dish 16.8. Dish 4: 200 fronds, free 0, each 0, dish 0."}
The rule in four dishes with 200 places each (a drawing, with made-up numbers). From left to right each frond makes fewer new ones. The dish as a whole gains 3.8, 16.8, 16.8 and 0 fronds per day.
:::

## From the rule to the equation

The plants do not wait for the end of a day, so we write a rate. Let $N$ be the number of fronds at the time $t$, $r$ the growth rate for each frond when there is no crowding, and $K$ the number of places. The share of places that are taken is $N/K$, and the free share is $1 - N/K$. The rule in symbols is

$$ \frac{dN}{dt} = r\,N \left(1 - \frac{N}{K}\right). $$ {#eq:f5-04-logistic}

::: definition def:f5-04-logistic-equation (Logistic equation) {lean="none: a name for a kind of model; its solution is stated as a proposition later in the chapter"}
The **logistic equation** says that a population grows at the rate $r N (1 - N/K)$. The growth for each individual is $r$ in an empty place, it falls in a straight line as the population $N$ rises, and it is zero at the level $K$.
:::

@fig:f5-04-boxes shows the same as a [[state-variable]] with one flow and two influences. The upper loop was in Chapter 3 already. The lower loop is new. A chain of influences with one minus in it holds back what drives it, and Chapter 7, Switches, has more to say about such loops.

::: figure fig:f5-04-boxes {fig=f5-04-boxes width=0.95 alt="A diagram. A rounded box named fronds, N. A solid arrow from the left enters it, marked new fronds. A dashed arrow with a plus goes from the box back to the solid arrow and is marked more mothers. A second dashed arrow with a minus goes from the box to a small circle named free share, and a dashed arrow with a plus goes from the circle to the solid arrow."}
The logistic equation as boxes and arrows. The fronds act on their own flow in two ways. By the upper path more fronds mean more buds. By the lower path more fronds mean less free space, and so fewer buds.
:::

In ecology this kind of rise is called [[logistic-growth>]], and $K$ has the name [[carrying-capacity>]]: the number of individuals that a place can keep up. Volume L2 teaches both for wild populations. Here we ask what the mathematics says and when to believe it.

## Three checks

*The empty dish.* When $N$ is much smaller than $K$, the bracket is close to 1, and the equation turns into $dN/dt = rN$. This is [[exponential-growth>]], the law of Chapter 3. So the new equation keeps the old one for small numbers.

*The full dish.* When $N = K$ the bracket is 0. Nothing changes, on this day or any later day.

*The units.* $N$ and $K$ are counts, so $N/K$ has no unit, and the bracket may subtract it from 1. The rate $r$ is in 1/day. Both sides are in fronds per day.

::: example ex:f5-04-dish-rates (The same dish on three days)
Take $r = \qty{0.4}{d^{-1}}$ and $K = 200$. With $N = 10$ fronds the dish gains
$$ \frac{dN}{dt} = r\,N\,(1 - N/K) = \qty{3.8}{d^{-1}}, $$
which is 3.8 fronds per day. With 100 fronds it gains $0.4 \times 100 \times 0.5 = 20$ per day. With 180 fronds it gains $0.4 \times 180 \times 0.1 = 7.2$ per day. The largest of the three is the one in the middle.
:::

## What the story leaves out

You should know what you agreed to. All fronds count as equal, young or old, at the edge or under a neighbour. A frond feels the crowd at once and not a week later. The dish keeps the same $K$ all the time. And the growth of each frond falls in a *straight line* with the crowd. No law of nature says so. It is an assumption, chosen because it is the simplest.

Real mats of duckweed do slow down when they are dense. In one experiment with common duckweed (*Lemna minor*) at 23 °C, the mat grew fastest at about 9 grams of dry plants on each square metre. Above about 180 grams it lost more than it made. The fall was no straight line, and thin mats also grew more slowly [@driever2005]. A newer study finds that plants in a dense mat grow slowly mainly because they shade each other [@vonsalzen2025]. So the lower loop is real, and the straight line is our simplification. The next section shows a living thing for which the line comes close.

::: check chk:f5-04-fourth-day
Take the table one step further, to day 5. How many fronds are there? Compare with a dish of endless size, in which each day multiplies the fronds by 1.4.
:::
