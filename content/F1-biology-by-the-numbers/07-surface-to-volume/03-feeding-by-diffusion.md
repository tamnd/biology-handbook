---
title: Feeding by diffusion
---

A cell with no pump and no blood moves its food the only way an open drop can: by diffusion. Each molecule wanders, knocked this way and that by the molecules around it, and over time it drifts from where it is crowded to where it is sparse. This wandering has a cost written into it. The [[diffusion-time>|diffusion time]], the time a molecule takes to spread a distance, does not grow with the distance. It grows with the distance squared.

Volume C1 meets this law for a protein, and Chapter 8, the slow walk, builds it step by step and pins down the number. Here we need only its size and its shape. The time $t$ to spread a distance $L$ is about
$$ t \approx \frac{L^2}{D}, $$ {#eq:f1-07-diffusion-time}
where $D$ is the diffusion coefficient, a benchmark that says how fast a given molecule spreads in a given medium. For a small food molecule such as sugar or oxygen in water, $D$ is about $\qty{1000}{\micro m^2/s}$. That number is good to a factor of ten and is all we need.

The square is the whole story. Each time the distance grows ten times, the time grows a hundred times. @fig:f1-07-chapter-map set this stop against the last two; the law behind it decides how far a cell can reach.

::: example ex:f1-07-crossing-times (How long to cross a cell, and a body)
Put a few distances into @eq:f1-07-diffusion-time with $D = \qty{1000}{\micro m^2/s}$. To cross a bacterium, $L = \qty{1}{\micro m}$, takes $t \approx 1/1000 = \qty{1e-3}{s}$, a thousandth of a second. To cross one of your cells, $L = \qty{20}{\micro m}$, takes $t \approx 400/1000 = \qty{0.4}{s}$. To cross a millimetre, $L = \qty{1}{mm} = \qty{1000}{\micro m}$, takes $t \approx \qty{1e6}{\micro m^2} / \qty{1000}{\micro m^2/s} = \qty{1000}{s}$, about seventeen minutes. To cross ten centimetres, the width of an organ, would take $\qty{1e9}{s}$, over thirty years.
:::

So diffusion is quick across a cell and hopeless across a body. A molecule crosses a bacterium in a thousandth of a second and one of your cells in under a second. To cross a few centimetres it would need a human lifetime. No large body can wait that long for its food, which is why you have a heart and blood, and a bacterium needs neither.

## How small must a cell be?

Turn the law into a size. A cell lives only while food reaches its middle as fast as the middle burns it. An active cell uses the oxygen in its own volume in a time of about a second to a minute. For diffusion to keep up, the time to cross the cell must be no longer than that. Set the crossing time to the shorter end and solve for the width.

::: estimate est:f1-07-diffusion-limit (How small a cell must be to feed by diffusion)
Set the crossing time of @eq:f1-07-diffusion-time equal to the time a cell can wait for food, about $t = \qty{10}{s}$ for an active cell, with $D = \qty{1000}{\micro m^2/s}$. Solve for the width:
$$ L = \sqrt{D\,t} \approx \sqrt{\qty{1000}{\micro m^2/s} \times \qty{10}{s}} = \sqrt{\qty{1e4}{\micro m^2}} = \qty{100}{\micro m}. $$
So a cell fed by diffusion on its own must stay under about \qty{100}{\micro m} across, and a hungrier cell that burns its store in a second must stay under about \qty{30}{\micro m}. Good to a factor of ten, the limit is somewhere below a millimetre. Most cells are between \qty{1}{} and \qty{20}{\micro m} across, well inside the limit, which is no accident: a cell too large to feed its middle does not live.
:::

Hold the two numbers together. The surface-to-volume ratio of @sec:surface-over-volume said a large body has little skin for its bulk. The diffusion time says that even the food that does cross the skin cannot reach far inward. A large single cell loses on both counts: too little skin, and too far to the middle. The way out is not to be one large cell at all. The next section shows the ways a body takes.

## See it in a potato

You can watch the diffusion limit in a vegetable. A potato is packed with cells, and food colour creeps between and into them slowly, the way food creeps into a cell. Soak cubes of three sizes in the same colour for the same time, then cut them open. The colour reaches the same depth in all three, because the colour knows nothing of the size of the cube. What differs is how much pale core is left behind.

::: lab lab:f1-07-potato-cubes (Potato cubes in food colour) {kind=home kit=kitchen adult=true hazard=1 minutes=40 days=1 replicates=3 control="a cube of each size left in plain water, cut at the same time as the others" people=none}
*Question.* Soak potato cubes of \qty{1}{}, \qty{2}{} and \qty{3}{cm} in food colour for a day, then cut each in half. The coloured rim is the same depth on all three. Which cube has the largest share of its volume coloured, and why?

*Your prediction.* Write down, before you start, which cube you think will look the bluest right through, and the fraction of each cube you expect to be coloured.

::: safety
An adult cuts the potato, both into cubes and open at the end. The knife is sharp, so keep your fingers clear and cut on a board. Food colour stains hands, clothes and worktops: wear old clothes and wipe spills at once. Do not eat the potato after the lab. Wash your hands before and after.
:::

*You need.* From the kitchen: two or three large potatoes, strong food colour, a ruler with millimetres, a knife, a chopping board, four cups or small bowls, and water.

*Steps.*

1. An adult cuts cubes as square as you can make them: three of \qty{1}{cm}, three of \qty{2}{cm} and three of \qty{3}{cm}. Trim them so the sides are flat.
2. Mix a strong colour: many drops in a little water, enough to cover the cubes. Share it between three cups so each cube sits in the same deep colour.
3. Put one cube of each size in its own cup of colour. Put one more cube of each size in a cup of plain water: this is the control.
4. Leave them a day in a cool place. Lift each cube out, pat it dry, and an adult cuts it in half.
5. With the ruler, measure the depth of the coloured rim in the middle of a cut face. Do this on each cube and on each control.

*Analysis.* The rim should be about the same depth $x$ on all three sizes. Work out the coloured share of each cube. A cube of edge $a$ keeps a pale core of edge $a - 2x$, so the coloured share is
$$ 1 - \left(\frac{a - 2x}{a}\right)^3. $$
With a rim of $x = \qty{3}{mm}$, the \qty{1}{cm} cube is coloured right through, the \qty{2}{cm} cube keeps a small core, and the \qty{3}{cm} cube is mostly pale. The small cube wins because it has the most skin for its volume, the lesson of @sec:surface-over-volume in a bowl.

*What could be wrong.* The rim has no sharp edge, so pick one shade of blue and keep to it for every cube. The knife drags colour across the cut, so wipe it between cubes. A cube with uneven sides takes up colour faster at a corner, where two faces meet.

*Cleaning.* The potato goes in the kitchen waste, not down the sink. Rinse the cups and wipe the board.

*Next.* Cut one cube into eight small cubes before you soak it, and soak a whole cube of the same size beside it. After a day, which heap is bluer right through?
:::

::: misconception mis:f1-07-big-cube-deeper
Many people expect the large cube to soak colour deeper, because it sits in more liquid. It does not. Each molecule of colour wanders in the same potato and feels nothing of the size of the cube. The rim is the same depth on every cube; only the share of pale core changes. Depth is set by time and the medium, not by the size of the block. The cubes of @lab:f1-07-potato-cubes show it.
:::

::: check chk:f1-07-cross-a-millimetre
Using @eq:f1-07-diffusion-time with $D = \qty{1000}{\micro m^2/s}$, about how long does a food molecule take to cross \qty{2}{mm}? Why does this rule out a single living cell that size, fed only by diffusion?
:::

::: check chk:f1-07-two-reasons
A large single cell is in trouble for two separate reasons at once. Name both, one from @sec:surface-over-volume and one from this section.
:::
