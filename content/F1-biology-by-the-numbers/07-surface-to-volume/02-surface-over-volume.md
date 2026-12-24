---
title: Surface over volume
---

The one number that measures all of this is the [[surface-to-volume-ratio>|surface-to-volume ratio]]: the surface of a body divided by its volume. Volume C1 meets it for a cell. Here we watch what it does as a body changes size. For the cube of @eq:f1-07-cube the ratio is
$$ \frac{S}{V} = \frac{6a^2}{a^3} = \frac{6}{a}. $$ {#eq:f1-07-cube-ratio}

The edge $a$ sits on the bottom. So the larger the cube, the smaller the ratio. A cube with an edge of one unit has a ratio of six; a cube with an edge of ten units has a ratio of six tenths, ten times less. The surface for each unit of the inside falls as one over the edge.

Few living things are cubes, and many loose cells are close to balls, so take a ball too. A ball of radius $r$ has a surface $4\pi r^2$ and a volume $\frac{4}{3}\pi r^3$. Divide the one by the other and the factors of $\pi$ and the fours cancel:
$$ \frac{S}{V} = \frac{4\pi r^2}{\frac{4}{3}\pi r^3} = \frac{3}{r}. $$ {#eq:f1-07-ball-ratio}

The form is the same as for the cube: a number over a length. The number changes with the shape, six for a cube by its edge, three for a ball by its radius, but the length is always on the bottom. This is the pattern that holds for every shape.

::: definition def:f1-07-scaling (Surface-to-volume scaling)
**Surface-to-volume scaling** is the rule for how the surface-to-volume ratio of a body changes as the body changes size with its shape kept. Because the surface grows as the square of the length and the volume as the cube, the ratio falls as one over the length:
$$ \frac{S}{V} \propto \frac{1}{L}, $$ {#eq:f1-07-scaling}
where $L$ is any one length that fixes the size, such as the edge of a cube or the radius of a ball. Make a body ten times longer, and the surface for each unit of its inside falls to a tenth.
:::

The shape need not be simple, and the rule does not care. Take any body at all, with every bump and fold it has. Draw it again with every length $L$ times as long. Each small patch of its skin grows in two directions, so it becomes $L^2$ times as large. Each small block of its inside grows in three directions, so it becomes $L^3$ times as large. The surface over the volume therefore changes by $L^2/L^3 = 1/L$. The shape dropped out of the sum. What matters is only that the shape is kept.

Read the words "with its shape kept" with care. They are the escape. A body that grows and also becomes flat, or long, or folded, has changed its shape and is not in @eq:f1-07-scaling at all. @sec:fold-branch-and-flatten is the story of living things that take the escape. First, see how far the ratio falls across life.

## From a bacterium to a body

Put three sizes side by side: a bacterium about one micrometre wide, one of your own cells about twenty micrometres wide, and your whole body about one metre tall. Treat each as a rough cube or ball and read off its surface-to-volume ratio. The three sit a long way apart.

::: estimate est:f1-07-three-ratios (The ratio for a bacterium, a cell and a body)
Take each body as a rough cube of edge $L$ and use $S/V = 6/L$ from @eq:f1-07-cube-ratio. A bacterium of $L = \qty{1}{\micro m}$ has
$$ \frac{S}{V} \approx \frac{6}{\qty{1}{\micro m}} = \qty{6}{\micro m^{-1}} = \qty{6e6}{m^{-1}}. $$
One of your cells, at $L = \qty{20}{\micro m}$, has $S/V \approx 6/20 = \qty{0.3}{\micro m^{-1}} = \qty{3e5}{m^{-1}}$. Your whole body, at $L = \qty{1}{m}$, has $S/V \approx \qty{6}{m^{-1}}$. From the bacterium to the body the ratio falls from about $\qty{6e6}{m^{-1}}$ to about $\qty{6}{m^{-1}}$, a fall of a million. Each of these is good only to about a factor of ten, because a cell and a body are not true cubes, but the gap of a million is far too wide to be closed by the shape.
:::

So the skin that serves each unit of your inside is about a million times less than the skin that serves each unit of a bacterium. This answers the first Predict question: the factor is a million, not a thousand and not ten. @fig:f1-07-ratio-falls draws the three on one falling line, with the width of the body across the bottom and the ratio up the side.

::: figure fig:f1-07-ratio-falls {fig=f1-07-ratio-falls width=0.85 alt="A chart with powers of ten on both axes. Across the bottom, the width of a body from one micrometre to ten metres. Up the side, the surface-to-volume ratio in units of one over metre, from one to ten million. A straight line falls from top left to bottom right, from about six million at one micrometre down to a few at a metre. Three points sit on the line: a bacterium at one micrometre with a ratio near six million, a human cell at twenty micrometres with a ratio near three hundred thousand, and a whole person at one metre with a ratio near six. Each step along an axis is a factor of ten, and the line falls one step for every step across, showing the ratio falls as one over the length."}
The surface-to-volume ratio against the width of a body, each axis by powers of ten. The line falls one step for every step across: the ratio falls as one over the length. A bacterium, a human cell and a person sit a million apart from end to end.
:::

The fall is the whole problem of being large. A bacterium has so much skin for its bulk that it can take in all its food and breathe out all its waste across that skin, with room to spare. Your body has so little that its bare skin could never feed its inside. The next section measures why, by turning the thin skin of a large body into a time: the time that food takes to reach the middle.

::: check chk:f1-07-ratio-of-a-ball
A sea urchin egg is a ball about \qty{100}{\micro m} across. Use @eq:f1-07-ball-ratio to find its surface-to-volume ratio. Is it larger or smaller than the ratio of one of your cells, about \qty{20}{\micro m} across?
:::

::: check chk:f1-07-same-shape
Two animals have the same shape, but one is twice as tall as the other. Whose surface-to-volume ratio is larger, and by what factor? Which of the two loses heat faster for its weight?
:::

::: check chk:f1-07-why-six
The number on top of the ratio is six for a cube and three for a ball. Explain in one sentence why the number changes with the shape but the length always stays on the bottom.
:::
