---
title: The square and the cube
---

Take a cube with an edge of length $a$. It has six flat faces, and each face is a square of area $a^2$. So its whole surface $S$ is six of them, and its volume $V$ is the edge taken three times:
$$ S = 6a^2, \qquad V = a^3. $$ {#eq:f1-07-cube}

These two formulae carry the whole chapter. Look at the powers. The surface has $a^2$: it is an area, and it grows as the square of the length. The volume has $a^3$: it grows as the cube. Make the edge twice as long, and the surface grows four times while the volume grows eight. The volume races ahead.

::: figure fig:f1-07-square-and-cube {fig=f1-07-square-and-cube width=0.85 alt="On the left a flat square of side a, with its area a squared marked on the face. On the right a solid cube of edge a, with its volume a cubed marked inside and one face shaded to show its area a squared. Below, a small cube of edge one unit and a cube of edge two units stand side by side. The small cube has surface six and volume one. The large cube has surface twenty-four and volume eight. A note reads: double the edge, and the surface grows four times while the volume grows eight times."}
Area grows as the square of length, volume as the cube. Double the edge of a cube, and its six faces each grow four times, so the surface grows four times. The volume grows eight times. The volume always wins as size goes up.
:::

::: example ex:f1-07-double-the-cube (Double the edge of a cube)
A cube with an edge $a = \qty{1}{cm}$ has a surface $S = 6a^2 = \qty{6}{cm^2}$ and a volume $V = a^3 = \qty{1}{cm^3}$. Now double the edge to $a = \qty{2}{cm}$. The surface is $6 \times 2^2 = \qty{24}{cm^2}$, four times as large. The volume is $2^3 = \qty{8}{cm^3}$, eight times as large. The edge grew by two, the surface by $2^2 = 4$, and the volume by $2^3 = 8$. Each power counts the number of directions the shape grows in: a face spreads in two, a block fills in three.
:::

## Cut a cube and the surface appears

The same arithmetic runs the other way, and the other way is easier to see. Keep the material fixed and cut it small. Take one cube and slice it in half along each of its three directions. You now have eight small cubes, each with half the edge. The material has not changed, so the volume is the same. But every cut opens two new faces that were inside and are now skin. @fig:f1-07-cube-split follows the cuts.

::: figure fig:f1-07-cube-split {fig=f1-07-cube-split width=1 alt="Three panels at one scale. First, one cube with edge four units, its surface ninety-six square units and its volume sixty-four cubic units. Second, the same block cut into eight cubes of edge two units, drawn a little apart, with the newly opened inner faces shaded; the total surface is one hundred and ninety-two square units and the volume is still sixty-four. Third, the block cut into sixty-four cubes of edge one unit, total surface three hundred and eighty-four square units, volume still sixty-four. Below each panel the surface-to-volume ratio is printed: one and a half, then three, then six per unit of length. The total surface doubles from panel to panel while the volume holds."}
One cube, then eight, then sixty-four. Nothing is added and nothing is lost, so the volume holds at sixty-four cubic units. The inner faces that each cut opens are shaded. The total surface doubles from panel to panel, and the surface for each unit of volume climbs from one and a half to six.
:::

::: example ex:f1-07-cut-the-cube (One cube becomes sixty-four)
Start with a cube of edge $a = \qty{4}{}$ units. Its surface is $6 \times 4^2 = \qty{96}{}$ square units and its volume is $4^3 = \qty{64}{}$ cubic units. Cut it into sixty-four small cubes, four along each edge, each of edge $\qty{1}{}$ unit. Each small cube has a surface of $6 \times 1^2 = \qty{6}{}$ square units, so the sixty-four together have
$$ 64 \times 6 = \qty{384}{} \text{ square units}. $$
The volume is still sixty-four cubic units, because no material was lost. The same material now carries four times the surface. Chop a thing fine, and you make a great deal of skin from nothing but cuts.
:::

This is why a heap of small potatoes gives far more peel than one large potato of the same mass. It is why sugar as fine powder dissolves faster than a sugar cube, and why a splinter of wood catches fire where a log only chars. Small means a large surface for the material inside. The next section turns this into the one number that measures it.

::: check chk:f1-07-triple-the-edge
A cube has its edge made three times as long, with its shape kept. By what factor does its surface grow, and by what factor does its volume grow?
:::

::: check chk:f1-07-eight-cubes
You cut a wooden cube of edge \qty{6}{cm} into cubes of edge \qty{2}{cm}. How many small cubes do you get, and by what factor does the total surface grow? The volume does not change: why not?
:::
