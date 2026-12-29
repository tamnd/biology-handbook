---
title: Food that arrives by diffusion
---

Take a lump of sugar out of the box, the size that goes into a cup of coffee. Dissolve it in four Olympic swimming pools. Stir well, and taste. You notice nothing.

That is about the strength of glucose in the open Atlantic. In the surface water of the central part of the ocean, glucose lies between 0.5 and 2.7 nanomoles in a litre [@munozmarin2013]. We take 2 nanomoles, which is $c = \qty{2e-6}{mol/m^3}$. In a cube with a side of \qty{1}{\micro m} floats about one molecule of glucose. A bacterium of the open sea has a thirtieth of that volume, and it lives. How does food reach a cell in such thin soup?

## Through one shell after another

By [[diffusion]]. A sugar molecule in water is hit from all sides, and it wanders. The [[diffusion-coefficient]] says how fast it spreads: for glucose in water at 25 °C it is \qty{6.7e-10}{m^2/s} [@koch1996; @bionumbers109504].

Volume C1 used this to feed a round cell. It gave the supply $4\pi DRc$, for a cell with the radius $R$. One step there was taken on trust: how steeply the food thins out towards the skin. @fig:b1-04-shells shows the way to it in four steps.

::: mechanism mech:b1-04-shells (How food flows to a round cell)
1. *A sink.* The cell takes up each molecule that touches its surface. So at the surface the concentration is near zero, and far away it is $c$.
2. *A flow.* More molecules wander from the full side to the empty side than back. The sum of all this wandering is a flow towards the cell.
3. *Shells.* Draw a shell in the water around the cell, like the skin of an onion, and a second one further out. After a while the picture is steady, and nothing piles up between the two. So the same number of molecules passes each shell in each second.
4. *A curve.* An outer shell has more area, so the same flow is spread more thinly, and the concentration rises gently there. Near the cell the shells are small, and it rises steeply.

::: figure fig:b1-04-shells {fig=b1-04-shells width=1 alt="Four panels. Panel a: a round cell among dots, with few dots near it. Panel b: the same cell, with zigzag paths of three molecules and thick arrows that point inwards from four sides. Panel c: two dashed circles around the cell, each crossed by the same four arrows. Panel d: a curve of the concentration against the distance from the centre in cell radii, from 1 to 10. It starts at zero, reaches one half at 2 and nine tenths at 10."}
Food around a round cell that takes up all that arrives. (a) to (c) The dots are sugar molecules, and their number is made up. (d) The concentration in the water, calculated. At a distance of one radius from the surface it is half of the value far away.
:::
:::

The rest of the chapter rests on the result. In words: the larger the round cell, the less food each piece of it gets. The amount falls with the square of the radius.

::: proposition prop:b1-04-supply-falls (The supply for each unit of volume)
A round cell with the radius $R$ lies in still water. Food in the water has the diffusion coefficient $D$, and its concentration far away is constant, $c$. The picture is steady. Then the largest amount of food that can reach the cell in each second, for each unit of its volume, is
$$ \frac{3Dc}{R^2}. $$ {#eq:b1-04-supply}
The cell gets this amount when its surface takes up all that arrives. A cell of twice the radius gets a quarter.
:::

::: proof
Let $J$ be the amount that flows inwards through a shell of the radius $r$ in each second, where $r \ge R$. The shell has the area $4\pi r^2$. The flow through each unit of area is $D$ times the slope of the concentration. So
$$ J = 4\pi r^2 D\,\frac{dc(r)}{dr}, \qquad\text{hence}\qquad \frac{dc(r)}{dr} = \frac{J}{4\pi D r^2}. $$
Nothing piles up between the shells, so $J$ is the same number for each $r$. The function with this slope that reaches $c$ far away is
$$ c(r) = c - \frac{J}{4\pi D r}. $$
You can check it: the slope of $-1/r$ is $1/r^2$.

A concentration cannot be below zero. At the surface this means $c - J/(4\pi DR) \ge 0$, so $J \le 4\pi DRc$. The two sides are equal when the concentration at the surface is zero, which is when the surface takes up all that arrives.

The volume of the cell is $\frac{4}{3}\pi R^3$. Divide the largest flow by it:
$$ \frac{4\pi DRc}{\frac{4}{3}\pi R^3} = \frac{3Dc}{R^2}. $$
Put $2R$ in the place of $R$. The lower line becomes $4R^2$, and the result is a quarter.
:::

The Lean version of this statement is still to be written. It would check the mathematics of the model, and not whether a real cell in the sea is like the model.

The proof also gives the curve of @fig:b1-04-shells. With $J = 4\pi DRc$ the concentration is $c(r) = c\,(1 - R/r)$. At $r = 2R$ it is half of $c$, and at $r = 10R$ it is nine tenths.

## A small cell and two larger ones

Now put in real numbers. *Pelagibacter*, a common bacterium of the open sea, has a dry mass of about 12 femtograms, that is \qty{1.19e-14}{g} [@cermak2017]. As a rule of thumb, half of the dry mass of a cell is carbon. That much carbon is in 50 million glucose molecules, and we ask how long the cell needs to catch them. The model cell is round and eats only glucose.

::: example ex:b1-04-sea-cell (A day's food in the open sea)
Take a round cell with $R = \qty{2.0e-7}{m}$, about the size of *Pelagibacter*. For glucose $D = \qty{6.7e-10}{m^2/s}$ and $c = \qty{2e-6}{mol/m^3}$. The largest supply for each cubic metre of the cell is
$$ \frac{3Dc}{R^2} = \qty{0.10}{mol/(m^3 s)}. $$
For the whole cell it is $J = 4\pi DRc = \qty{3.4e-21}{mol/s}$. One mole is $\const{N_A}$ molecules, so about 2,030 glucose molecules can arrive in each second. For 50 million the cell needs 24,600 seconds, a little less than 7 hours.
:::

The soup is thin, and it is still enough. Now let the cell be larger and change nothing else. A cell of ten times the radius needs a thousand times the sugar and gets ten times as much.

| Radius | Molecules in each second | Supply for each volume, mol/(m³ s) | Time to catch its own carbon |
| --- | --- | --- | --- |
| \qty{0.2}{\micro m} | 2,030 | 0.10 | 7 hours |
| \qty{2}{\micro m} | 20,300 | 0.0010 | 28 days |
| \qty{20}{\micro m} | 203,000 | 0.000010 | 7.8 years |

The largest of the three catches the most and starves first. These are upper limits, for the model gives the cell each molecule that arrives. The real *Pelagibacter* lives on many small molecules, not on glucose only. In a laboratory its number doubled in about 35 hours [@zhao2017].

## How do we know what is in the sea?

The table rests on one number, the 2 nanomoles. No scale can weigh so little sugar in salt water. How was it measured?

::: evidence ev:b1-04-sugar-in-the-sea (How much glucose is in sea water?)
*Question.* How much glucose is free in the surface water of the Atlantic?

*Method.* María del Carmen Muñoz-Marín and co-workers let the bacteria of the water do the measuring. At 38 places they filled small tubes with \qty{1.6}{mL} of fresh sea water. They added glucose with radioactive hydrogen in it, in several tiny amounts from 0.25 to 1.25 nanomoles in a litre. At four times within 90 minutes they stopped a tube and counted how much label was in the cells [@munozmarin2013].

*The idea.* The cells cannot tell the labelled sugar from the sugar that was there before. When much sugar is there already, a small addition changes little. When there is almost none, each addition makes the pool turn over more slowly. So the time to use up the pool is drawn against the amount added. The straight line through the points is carried on to the left. Where it meets the axis, it shows the amount that was there at the start.

*Control.* Each water sample is compared with itself, at several times and several additions. If uptake were not steady, the points would leave the straight line. The part of the paper that we read names no tube with dead cells, and that is a gap to ask about.

*Result.* From 0.5 to 2.7 nanomoles in a litre [@munozmarin2013].

*Rules out.* A sea with micromoles of free glucose. Then additions of a nanomole would have changed nothing.

*Open.* This is a mean over a millilitre. Close to a dying alga the sugar can be much higher for some minutes. How much food a cell finds in such spots is not settled.
:::

## A net with few knots

Sugar does not pass a membrane by itself. It is caught by [[receptor|receptors]] and carriers, and a cell needs them for a hundred different things. Must the whole surface be covered with sugar receptors?

Think of a fly in a room with one open window. It bumps against the walls again and again, and in the end it gets out. A sugar molecule near a cell does the same. When it touches the surface and misses a receptor, it does not leave at once. It bumps against the surface near the same place many more times.

Howard Berg and Edward Purcell calculated what that means [@berg1977]. A round cell has the radius $a$ and $N$ receptors. Each is a small round patch with the radius $s$. The share of the largest catch that the cell gets is
$$ \frac{Ns}{Ns + \pi a}. $$ {#eq:b1-04-receptors}

::: example ex:b1-04-half-the-catch (Half of the catch)
A cell has the radius $a = \qty{1000}{nm}$ and receptors with $s = \qty{1}{nm}$. It gets half of the largest catch when $Ns = \pi a$, so when
$$ N = \frac{\pi a}{s} = \qty{3142}{}. $$
These patches cover $N\pi s^2$ of the surface $4\pi a^2$. The share is $3142/(4 \times 10^{6}) = 0.00079$, less than a tenth of one percent.
:::

With 10,000 receptors the cell gets 76 percent, and with 30,000 it gets 91 percent. The surface still looks nearly empty, with room for receptors for a hundred other kinds of food. This answers your second prediction: half.

Does it help to swim? For a cell of \qty{1}{\micro m} at \qty{30}{\micro m} in a second, Berg and Purcell's calculation gives nearly no gain for small molecules such as sugar. Diffusion clears the space near the cell faster than the cell can leave it. Swimming pays when it leads to a place with more food [@berg1977].

## Diffusion on a kitchen table

::: lab lab:b1-04-dice-in-the-sea (A sugar molecule made of dice) {kind=home kit=kitchen hazard=0 minutes=60 days=1 replicates=20 people=none control="the same twenty walks are read for a small and for a large cell, so that the radius of the cell is the only difference"}
*Question.* A molecule starts close to a cell. How often does it hit the cell, and what changes when the cell has twice the radius?

*Your prediction.* The molecule starts 3 steps from the centre. The small cell has the radius 1 and the large cell the radius 2. How many of 20 molecules will hit each cell?

::: safety
The one danger is a die on the floor, where small children or pets could swallow it. Pick it up at the end. The paper goes into the paper waste.
:::

*You need.* Kit 0, the kitchen: one die, paper and a pen.

*Steps.*

1. Three numbers, $x$, $y$ and $z$, are the place of the molecule. The cell sits at 0, 0, 0. The molecule starts at 3, 0, 0.
2. Throw the die. With 1 add one to $x$, with 2 take one from $x$. With 3 add one to $y$, with 4 take one from $y$. With 5 add one to $z$, with 6 take one from $z$. Write down the new place.
3. After each step calculate $x^2 + y^2 + z^2$. It is the square of the distance from the centre.
4. When the sum is 4 or less for the first time, write "large cell hit". Go on with the walk.
5. When the sum is 1 or less, write "small cell hit" and stop. When the sum is 36 or more, the molecule is lost in the sea, and you stop.
6. Do 20 walks, of about 23 throws each.
7. *The control.* Count both hits from the same 20 walks. Then only the radius is different. To test the die, count your first 120 throws: each number should come about 20 times.

*From counts to an answer.* Divide the hits by 20 for each cell. A computer played 100,000 walks with these rules. The large cell was hit in 46 of 100 walks and the small one in 20 of 100. So with 20 walks you expect about 9 hits and 4 hits, and a difference of two or three from these is only chance. Twice the radius gives about twice the food. But the large cell has eight times the volume.

*What could be wrong.* A real molecule takes steps of all lengths in all directions, and it can come back from further away than 6 steps. The theory for smooth balls gives 50 and 20 of 100.
:::

::: check chk:b1-04-same-flow
Two shells lie around a cell, one at twice the radius of the other. Which one is passed by more molecules in a second? Which one has the steeper change of concentration?
:::

::: check chk:b1-04-richer-water
A pond holds 500 times as much glucose as the open sea. How does the time change in which a cell of \qty{20}{\micro m} can catch its own carbon? Is it a good place for a large cell?
:::

