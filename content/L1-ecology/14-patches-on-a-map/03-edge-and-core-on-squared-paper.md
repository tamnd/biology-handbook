---
title: Edge and core on squared paper
---

Take a sheet of squared paper and draw a square of 10 by 10 boxes. This is your forest. Now shade the outermost row of boxes on all four sides. The shaded boxes are the ground within reach of an edge. Count the boxes that stay white: 8 rows of 8, which is 64 of 100.

Draw a second forest of 4 by 4 boxes, and shade its outermost row in the same way. Only 4 of 16 boxes stay white. The rim now takes three quarters of the forest.

::: definition def:l1-14-core (Core area) {lean="none: a definition of life science with no formal content"}
The **core area** of a patch is the part that lies farther from every edge than a chosen edge effect reaches.
:::

A patch has one core for the wind and another for a shy bird. You must say which distance you mean before you can measure a core.

## A table by hand

Let the side of one box be the reach of the edge, say 100 m. Fill in the table yourself before you read the last column.

| Side of the square | Area | White boxes | All boxes | Share that is core |
| --- | --- | --- | --- | --- |
| 2 boxes, 200 m | 4 ha | 0 | 4 | 0 |
| 3 boxes, 300 m | 9 ha | 1 | 9 | 0.11 |
| 4 boxes, 400 m | 16 ha | 4 | 16 | 0.25 |
| 10 boxes, 1 km | 100 ha | 64 | 100 | 0.64 |
| 20 boxes, 2 km | 400 ha | 324 | 400 | 0.81 |

The rim takes one box from each end of a row, so a row that is $n$ boxes long keeps $n - 2$. The same is true for the columns. This can be written for any side and any reach.

::: proposition prop:l1-14-core-of-a-square (The core of a square patch)
A square patch has the side $a$. An edge effect reaches the distance $d$ into it from each side. Assume $d > 0$ and $a \ge 2d$. Then the share of the patch that is core is
$$ c = \left(1 - \frac{2d}{a}\right)^2, $$
and this share grows when $a$ grows and $d$ stays the same.

::: proof
The core is a square inside the patch. Each of its sides is $a - 2d$, because a strip of width $d$ is lost at both ends, and $a - 2d$ is not negative. Its area is $(a - 2d)^2$ and the area of the patch is $a^2$. The share is $(a-2d)^2/a^2 = (1 - 2d/a)^2$.

Now let $a$ grow. Then $2d/a$ gets smaller, so $1 - 2d/a$ gets larger. This number is never below 0, because $a \ge 2d$. The square of a number that is not negative grows when the number grows. So $c$ grows.
:::
:::

Check the two ends. When $a = 2d$ the two strips meet in the middle, and $c = 0$. When $a$ is many times larger than $d$, $2d/a$ is close to 0, and $c$ is close to 1. So a large patch is nearly all core, but no patch with an edge is core everywhere.

::: example ex:l1-14-three-sizes (The three sizes of the experiment)
Take the squares north of Manaus with a reach of 100 m, where the strong rise in tree deaths ends.

- 1 hectare has a side of 100 m. This is less than twice the reach, so there is no core. The rule does not hold here, and the answer is 0 from the drawing.
- 10 hectares have a side of 316 m. Then $c = (1 - 200/316)^2 = 0.135$. The core is 1.35 hectares.
- 100 hectares have a side of 1,000 m, and $c = (1 - 200/1000)^2 = 0.64$. The core is 64 hectares.

The large patch has ten times the area of the middle one, and 47 times its core. This answers the first question of your prediction.
:::

@fig:l1-14-core-squares draws the same squares and the curve of the rule.

::: figure fig:l1-14-core-squares {fig=l1-14-core-squares width=1 alt="Two panels. Panel a shows three squares drawn to one scale beside a scale bar of 500 metres. The square of 1 hectare is all pale. The square of 10 hectares is pale with a small dark square in its middle. The square of 100 hectares has a pale rim and a large dark middle. Panel b shows a curve of the share of the patch that is core against the side of the square from 0 to 3 kilometres. It is 0 up to a side of 0.2 kilometres, then rises steeply, passes 0.64 at 1 kilometre and flattens out below 1. Three dots mark the three squares."}
(a) Edge (pale) and core (dark) in squares of 1, 10 and 100 hectares, with a reach of 100 m. (b) The share that is core, from the rule in @prop:l1-14-core-of-a-square. The dots are the three squares of (a).
:::

## What the rule leaves out

The proof is about squares and distances, and it is certain. Whether a forest behaves like the drawing is a different question, to be tested each time.

- A real edge effect does not stop at a line. It fades, and the reach $d$ is a cut that we choose on a sloping curve.
- The matrix changes. When young forest closes the side, $d$ gets smaller, and core comes back.
- A corner gets wind and sun from two sides. In the forest near Manaus plots with two or more edges close by did have stronger effects [@laurance2007].
- A core is a place that an effect does not reach. A patch can have 1.35 hectares of core and still be too small for one pair of birds.

::: lab lab:l1-14-edge-and-core (Cut a forest without losing a tree) {kind=home kit=kitchen hazard=1 minutes=45 days=1 replicates=5 people=none control="the uncut sheet of 20 by 20 boxes, counted with the same rule"}
*Question.* How much core does a forest lose when a road or a field cuts it, although almost no box of forest is taken away?

*You need.* Squared paper, a pencil, a ruler, scissors and a coin.

*Your prediction.* One thin cut goes through the middle of a forest of 20 by 20 boxes. Write down which share of the core you expect to be lost: about 5, 10 or 30 percent.

::: safety
Cut away from your fingers, and pass the scissors with the handles first. Small children cut only with an adult beside them. The whole lab is done at a table. Do not measure along a real road.
:::

*Steps.*

1. Draw a square forest of 20 by 20 boxes. One box stands for 100 m by 100 m. Shade the outermost row all round and count the white boxes. This is the control: 324.
2. Draw the same forest again and cut the sheet in two halves of 10 by 20 boxes. Shade the outermost row of each half and count the white boxes of both.
3. Cut each half in two again, so that you have four squares of 10 by 10. Shade and count.
4. Now let chance make the cuts. Draw five new forests. Make three cuts in each. For each cut toss the coin: heads is along a line, tails across. Close your eyes and put the pencil on the sheet to choose the line. Shade and count.

*What to expect.* The two halves have $2 \times 8 \times 18 = 288$ white boxes. The four squares have $4 \times 64 = 256$. So one thin cut took 36 of 324 boxes, or 11 percent of the core, and no forest was lost on the map. Three random cuts scatter more, because a cut close to an old edge makes a narrow strip with no core.

*What could be wrong.* You count whole boxes, so a reach of half a box does not fit. Try it with a box of 50 m and a rim of two boxes. The answer should stay the same.
:::

::: check chk:l1-14-one-or-ten
Which has more core with a reach of 100 m: one square of 100 hectares, or ten squares of 10 hectares each? By how many times?
:::
