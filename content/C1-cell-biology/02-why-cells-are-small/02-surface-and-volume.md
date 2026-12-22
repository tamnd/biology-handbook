---
title: Surface and volume
---

Peel one large potato. Then peel the same mass of tiny ones. The tiny ones take all evening, and their heap of peel is far larger. The mass was the same, so where did all that skin come from?

A cell meets the same fact. Its skin is the [[cell-membrane>|membrane]], and all that the cell takes in or throws out must cross it. The food is used inside. So the surface limits how fast food can come in, and the volume sets how much food is needed. To see how the two change with size, take a cube and cut it, as in @fig:cube-strip.

::: figure fig:cube-strip {fig=c1-02-cube-strip width=1 alt="Three panels at one scale. First, one cube with an edge of 40 micrometres. Second, the same cube cut into 8 cubes of 20 micrometres, drawn a little apart. Third, 64 cubes of 10 micrometres. The total surface is printed below each: 9,600, 19,200 and 38,400 square micrometres. The total volume is 64,000 cubic micrometres each time."}
One cube, then 8, then 64. Nothing is added and nothing is lost. The faces that each cut opens are coloured. Watch the total surface: it doubles from panel to panel.
:::

::: example ex:cut-the-cube (One cube becomes 64)
A cube with the edge $a = \qty{40}{\micro m}$ has six square faces. Its surface $S$ and its volume $V$ are
$$ S = 6a^2 = \qty{9600}{\micro m^2}, \qquad V = a^3 = \qty{64000}{\micro m^3}. $$
Divide the one by the other. The result is $S/V = \qty{0.15}{\micro m^{-1}}$: each cubic micrometre of the inside has 0.15 square micrometres of skin to serve it.

Now cut the cube into $64$ small ones, with four along each edge. The edge of a small cube is $a/4 = \qty{10}{\micro m}$, so all of them together have the surface
$$ 64 \cdot 6 \left(\frac{a}{4}\right)^2 = \qty{38400}{\micro m^2}. $$
The volume is still \qty{64000}{\micro m^3}. The same inside now has four times the skin.
:::

The result does not need the number 40. Cut any cube into pieces that are $k$ times smaller along each edge. There are $k^3$ pieces, and each has a surface that is $k^2$ times smaller. So the total surface becomes $k^3/k^2 = k$ times as large.

::: proposition prop:cube-surface-volume (Surface and volume of a cube)
A cube with the edge $a > 0$ has the surface $6a^2$ and the volume $a^3$. So $S/V = 6/a$.
:::

::: proposition prop:cube-cut (Cut a cube)
Cut a cube with the edge $a$ into $k^3$ equal cubes with the edge $a/k$, where $k$ is a whole number and no material is lost. Then the total volume stays the same, and the total surface is $k$ times as large.
:::

## A number for the skin of a cell

The **surface-to-volume ratio** is the surface of a body divided by its volume. It says how much skin serves each unit of the inside. Few cells are cubes, and many loose cells are close to balls, so we need the ratio of a ball too.

::: proposition prop:sphere-surface-volume (Surface and volume of a ball)
A ball with the radius $r > 0$ has the surface $4\pi r^2$ and the volume $\frac{4}{3}\pi r^3$. So $S/V = 3/r$.
:::

A ball that is \qty{10}{\micro m} wide, as a small cell of your body is, has $r = \qty{5}{\micro m}$. Its ratio is $3/5 = 0.6$ square micrometres of skin for each cubic micrometre. A ball that is \qty{1}{mm} wide has 0.006, a hundred times less. @fig:surface-volume-curve shows the whole range, with four real cells on the curve.

::: figure fig:surface-volume-curve {fig=c1-02-surface-volume-curve width=0.85 alt="A chart with powers of ten on both axes. Across: the width of a ball from 1 to 1,000 micrometres. Up: surface over volume. A straight line falls from 6 to 0.006 per micrometre. Points on it mark a yeast cell, a cancer cell, a human egg and a frog egg. A human red blood cell is drawn as a point above the line."}
Surface over volume for balls of all widths. Each step along an axis is a factor of ten. One point is not on the line: the human red blood cell. It has more skin than a ball of its volume, because it is flat. @sec:cells-that-escape comes back to it.
:::

## Any shape will do

A real cell is not a cube and not a ball. Does the rule still hold? Take any body at all, with all its bumps and folds. Now draw it larger, with every length $k$ times as long, as in @fig:same-shape. Each small patch of skin grows in two directions, so it becomes $k^2$ times as large. Each small piece of the inside grows in three directions, so it becomes $k^3$ times as large. The shape did not matter. What matters is that it stays the same.

::: figure fig:same-shape {fig=c1-02-same-shape width=0.8 alt="An irregular cell with bumps, and beside it the same outline twice as long. One small square patch on the skin becomes four patches. One small cube of the inside becomes eight cubes."}
The same shape at two sizes, with $k = 2$. One patch of skin becomes four, and one block of the inside becomes eight. Each block of the inside is left with half as much skin.
:::

::: theorem thm:surface-volume-scaling (Skin falls behind bulk)
Let all lengths of a body grow by the factor $k > 0$, with no change of shape. Then the surface of the body divided by its volume is $1/k$ times what it was.
:::

::: proof
The surface grows by $k^2$ and the volume by $k^3$. So their ratio grows by $k^2/k^3 = 1/k$.
:::

::: lean thm:surface-volume-scaling
:::

Read the words "with no change of shape" again. They are the way out. A cell that grows and also becomes flat, or long, or folded, is not in this theorem at all. Many of the giants of @sec:cells-that-escape go through that gap.

## An egg that cuts itself

You can watch this in a pond in spring. The egg of the clawed frog (*Xenopus laevis*) is one round cell, about \qty{1.2}{mm} wide [@milo2015]. After it is fertilised, it divides twelve times, fast and almost in step, and it does not grow in that time [@newport1982]. So it is the cube of @fig:cube-strip, but alive. @fig:frog-egg-strip shows it.

::: figure fig:frog-egg-strip {fig=c1-02-frog-egg-strip width=1 alt="Five balls of the same size at one scale, with a bar of 1 millimetre. The first is one cell. The others are cut into 2, 4, 8 and then 4,096 cells, so the last one looks like fine sand."}
The egg of a clawed frog at 1, 2, 4, 8 and about 4,096 cells. The whole ball keeps its size. The drawings leave out the hollow that forms inside.
:::

::: example ex:frog-egg (How much membrane does the frog egg make?)
Twelve divisions give $2^{12} = 4096$ cells, if each cell divides each time. The total volume is the same, so each cell has $1/4096$ of the volume of the egg. Its width is smaller by the cube root:
$$ k = \sqrt[3]{4096} = \qty{16}{}. $$
By the reasoning of @prop:cube-cut, which works for any shape that is kept, the total surface is $16$ times that of the egg. An egg $x = \qty{1200}{\micro m}$ wide becomes cells about $x/k = \qty{75}{\micro m}$ wide.
:::

The rule of shape is now clear: as a cell grows, each part of its inside gets less skin. But there is a second problem. Even when enough food crosses the skin, it still has to get from the skin to the middle.

::: check chk:potato-again
You cut a cube of cheese with an edge of \qty{3}{cm} into cubes with an edge of \qty{1}{cm}. How many are there, and by what factor does the total surface grow?
:::

::: check chk:same-ratio
Cell A is a ball, \qty{10}{\micro m} wide. Cell B is a ball, \qty{20}{\micro m} wide. B has more membrane than A. Why can B still be the one that is short of membrane?
:::

::: check chk:grow-flat
A cell doubles its volume. It does so by growing into a sheet of twice the area and the same thickness. What happens to its surface-to-volume ratio? Does this break @thm:surface-volume-scaling?
:::
