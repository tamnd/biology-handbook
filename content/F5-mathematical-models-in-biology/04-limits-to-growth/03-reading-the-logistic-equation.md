---
title: Reading the logistic equation
---

A farmer grows duckweed as feed for ducks and skims some off each day. When is the best time to skim? With few plants on the pond, each buds fast, but there are few of them. On a full pond there are many plants, and hardly any buds. Somewhere between the two the pond makes the most. The equation tells where, before we solve it.

## Fastest in the middle

Take again the dish with $r = 0.4$ per day and $K = 200$, and write down what @eq:f5-04-logistic says at different numbers of fronds. This table has no time in it.

| Fronds | Each frond makes per day | The dish makes per day |
|---|---|---|
| 0 | 0.40 | 0 |
| 50 | 0.30 | 15 |
| 100 | 0.20 | 20 |
| 150 | 0.10 | 15 |
| 200 | 0 | 0 |
| 250 | $-0.10$ | $-25$ |

The middle column falls evenly from row to row. The last column climbs, turns at 100 and comes down again. @fig:f5-04-growth-parabola draws it. The curve is an arch, a parabola that meets zero at $N = 0$ and at $N = K$.

::: figure fig:f5-04-growth-parabola {fig=f5-04-growth-parabola width=0.95 alt="A graph. The horizontal axis is the number of fronds from 0 to 260, the vertical axis the growth of the dish in fronds per day from minus 30 to 25. An arch-shaped curve starts at zero, climbs to a top of 20 at 100 fronds, comes down to zero at 200 and goes below zero after that. An open circle stands at zero, a filled circle at 200, marked K. Arrows point to the right between them and to the left above 200."}
Growth of the whole dish against the number of fronds, for $r = 0.4$ per day and $K = 200$. Above the axis the number rises, below it the number falls. The arrows show which way it goes. They lead away from 0 and towards $K$.
:::

::: derivation der:f5-04-half-of-k (Growth is fastest at half of the ceiling) {lean="none: a short use of the derivative, written out here"}
The growth of the population is $r N - r N^2 / K$. At the top of the arch its slope against $N$ is zero. The slope of $r N$ is $r$, and the slope of $r N^2/K$ is $2 r N / K$. So at the top
$$ r - \frac{2\,r\,N}{K} = 0, \qquad N = \frac{K}{2}. $$
Put this into @eq:f5-04-logistic. The free share is one half, and the growth there is
$$ r \cdot \frac{K}{2} \cdot \frac{1}{2} = \frac{r\,K}{4}. $$ {#eq:f5-04-top-speed}
:::

::: example ex:f5-04-yeast-top-speed (The fastest hour of the yeast)
For Carlson's flask $r = \qty{0.53}{h^{-1}}$ and $K = 665$. The model says that the yeast grows fastest at half of 665, or 333 units, and that its speed there is
$$ \frac{r\,K}{4} = \qty{88.1}{h^{-1}}, $$
which is about 88 units per hour. Now look at the readings. The largest change in one hour is 93.4 units, from hour 7 to hour 8, when the mean amount was 304. So both the place and the size come out close.
:::

This is the first answer to the question of the farmer. In the model you take most when you keep the pond near half full. A problem at the end works out how much. A real pond is not the model, so begin with less and count.

## Above the ceiling

What if you tip 300 fronds into a dish for 200? The free share is $1 - 300/200 = -0.5$. Nothing in a dish can be minus one half free. But the equation goes on and gives $0.4 \times 300 \times (-0.5) = -60$ per day: fronds are lost. The biology behind the sign is that fronds die faster than new ones bud. The number falls to 258 after one day, to 235 after two, and then ever more slowly toward 200.

So the level $K$ draws the number from both sides. From below it rises to $K$, and from above it falls to $K$. The other level where nothing changes, $N = 0$, does the opposite. An empty dish stays empty, but a single frond is enough to leave it. Chapter 5, Phase lines and planes, turns such arrows into a method that works for equations that nobody can solve.

## What the ceiling is made of

We called $K$ the number of places. For a frond in a dish that is a fair picture. For yeast in wort it is not, since the flask is nowhere near full of cells. Where does $K$ come from then?

Go back to the parent of all these equations: change is what comes in minus what goes out. For a population this means births minus deaths. Say that crowding acts on both, each in the simplest way. Each individual gives birth at the rate $b_0$ when it has room, and $b_1$ less for each further individual. Each dies at the rate $d_0$ when it has room, and $d_1$ more for each further individual.

::: derivation der:f5-04-births-deaths (The ceiling from births and deaths) {lean="none: a rearrangement of terms, written out here"}
The change is births minus deaths:
$$ \frac{dN}{dt} = (b_0 - b_1 N)\,N - (d_0 + d_1 N)\,N. $$
Collect the terms without $N$ in the bracket and those with it:
$$ \frac{dN}{dt} = \big[(b_0 - d_0) - (b_1 + d_1)\,N\big]\,N. $$
Compare with @eq:f5-04-per-head. The growth for each individual in an empty place is $r$, and it is zero at $K$. So
$$ r = b_0 - d_0, \qquad K = \frac{b_0 - d_0}{b_1 + d_1}. $$ {#eq:f5-04-made-of}
:::

::: example ex:f5-04-snail (A snail in the dish)
Fronds bud at $b_0 = \qty{0.50}{d^{-1}}$ and die at $d_0 = \qty{0.10}{d^{-1}}$. Crowding takes $b_1 = \qty{0.0015}{d^{-1}}$ from the budding for each frond and adds $d_1 = \qty{0.0005}{d^{-1}}$ to the dying. Then $r = b_0 - d_0 = \qty{0.40}{d^{-1}}$, and
$$ K = \frac{b_0 - d_0}{b_1 + d_1} = 200. $$
Now a snail comes in and eats, so that the death rate $d_0$ doubles to 0.20 per day. The dish is as large as before. But $r$ is now 0.3 per day, and $K = 0.3 / 0.002 = 150$. (The numbers are made up.)
:::

Three things follow. First, at the ceiling life goes on. In the dish without the snail each of the 200 fronds still makes 0.2 new ones per day, and as many die. The number rests, the fronds do not. Second, $K$ is no property of a species and no property of a dish. It belongs to a species in its conditions, and a snail, a cloudy week or a spoon of plant food moves it. Third, you cannot see from a curve what $K$ is made of. Fewer births and more deaths give the same equation.

::: check chk:f5-04-same-speed
The dish gains 15 fronds per day. How many fronds does it hold? Find both answers in the table, and say what you would measure to tell them apart.
:::

::: check chk:f5-04-snail-food
Which of $b_0$, $b_1$, $d_0$ and $d_1$ change, and does $K$ go up or down? (a) An insect larva eats fronds. (b) You add plant food to poor water. (c) You put the dish in a darker place.
:::
