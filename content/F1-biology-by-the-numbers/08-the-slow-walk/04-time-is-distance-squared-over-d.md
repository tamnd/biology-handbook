---
title: Time is distance squared over D
---

The law $\langle x^2\rangle = 2Dt$ looks forward: give it a time, and it returns how far the crowd has spread. Turn it around and it looks back. Ask how long a molecule needs to wander a set distance $x$, put $x^2$ in the place of $\langle x^2\rangle$, and solve for the time:

$$ t = \frac{x^2}{2D}. $$

This is the [[diffusion-time>]] of the distance $x$, and it is the one result to carry out of this chapter. The time grows with the *square* of the distance. Make the distance ten times larger and the time grows a hundredfold. The distance enters squared because the walk treads the same ground again and again, and the longer the walk, the more of its effort is wasted going over old steps.

::: principle prin:f1-08-square-law (The diffusion time grows as the square of the distance) {scope="a molecule spreading by diffusion through a still medium, with the coefficient D measured for that molecule and medium; it fails where a flow or a motor carries the molecule" evidence=ev:f1-08-perrin}
The time for a molecule to wander a distance $x$ by diffusion is about $t \approx x^2/(2D)$, where $D$ is its diffusion coefficient. The time grows with the square of the distance: ten times as far is a hundred times as long. So diffusion is quick over short distances and hopeless over long ones, with no sharp line between.
:::

The rule earns its keep across the sizes of life. Take a small molecule, with $D \approx \qty{1000}{\micro m^2/s}$, and send it across three distances: a bacterium, one of your body cells, and the length of a nerve. Each is a quick [[fermi-estimate]], good to a factor of a few.

::: estimate est:f1-08-cross-coli (How long to cross a bacterium?)
A small molecule crosses an *Escherichia coli* cell, about \qty{1}{\micro m} wide, with $D \approx \qty{1000}{\micro m^2/s}$. The diffusion time is
$$ t = \frac{(\qty{1}{\micro m})^2}{2 \times \qty{1000}{\micro m^2/s}} \approx \qty{5e-4}{s}. $$
About half a thousandth of a second. A signal or a fuel molecule crosses the whole cell in less than a millisecond, far quicker than any reaction the cell runs. At this size diffusion is a free and instant delivery service, and the bacterium can trust it to carry things from side to side.
:::

::: estimate est:f1-08-cross-human (How long to cross one of your cells?)
One of your body cells is about \qty{20}{\micro m} across, twenty times wider than the bacterium. With the same small molecule and the same $D \approx \qty{1000}{\micro m^2/s}$,
$$ t = \frac{(\qty{20}{\micro m})^2}{2 \times \qty{1000}{\micro m^2/s}} \approx \qty{0.2}{s}. $$
About a fifth of a second. Twenty times the distance gives $20^2 = 400$ times the time, so the crossing jumps from half a millisecond to a fair fraction of a second. Diffusion still works across a body cell, but it is now slow enough that the cell must plan around it, not take it for granted.
:::

::: estimate est:f1-08-down-nerve (How long to travel the length of a nerve?)
A nerve cell can run \qty{1}{m}, from your spine to your toe. Send the same small molecule the whole length by diffusion, with $D = \qty{1e-9}{m^2/s}$, the same \qty{1000}{\micro m^2/s} written in metres:
$$ t = \frac{(\qty{1}{m})^2}{2 \times \qty{1e-9}{m^2/s}} \approx \qty{5e8}{s}. $$
That is about sixteen years. For a protein, a hundred times slower, it stretches past a thousand years, longer than any cell lives and longer than recorded history. Diffusion cannot deliver down a nerve. The molecule would die of old age on the way.
:::

So the same molecule, under the same law, is quick, then slow, then hopeless, as the distance climbs from a micrometre to a metre. @fig:f1-08-time-vs-distance draws the whole range on one chart. Read off the time for any distance you like, and watch the line climb two steps for every one step across, which is the square law drawn straight.

::: figure fig:f1-08-time-vs-distance {fig=f1-08-time-vs-distance width=0.9 alt="A chart with powers of ten on both axes. The horizontal axis is distance, from one micrometre to one metre. The vertical axis is diffusion time, from a ten-thousandth of a second up to more than a thousand years. A single straight line rises two steps for every one step across, the square law. Three points are marked on the line: a bacterium at one micrometre and about half a millisecond; a body cell at twenty micrometres and about a fifth of a second; and a nerve at one metre and about sixteen years. A small corner under the line shows one step across and two steps up. Marks on the time axis read one millisecond, one second, one hour, one day, one year and a thousand years. A dashed line high up marks the region where diffusion is too slow and a cell must pump or push a flow instead."}
The time to diffuse a distance for a small molecule in water, $t = x^2/(2D)$ with $D = \qty{1000}{\micro m^2/s}$. Each step to the right costs two steps up. A bacterium, a body cell and a nerve are marked. Above the dashed line diffusion is too slow to be useful, and a cell must pump or flow instead. Numbers from @est:f1-08-cross-coli, @est:f1-08-cross-human and @est:f1-08-down-nerve.
:::

The chart has no cliff and no wall. The line is smooth, and the same molecule obeys the same rule at every size. What changes is only the distance, and the distance is squared. That one fact, read from left to right, is the reason a bacterium can be lazy about moving things about and a nerve cannot. The next section reads the chart across the whole of life.

::: check chk:f1-08-five-times-wider
A molecule crosses a cell in \qty{0.2}{s}. A second cell is five times as wide. Using the square law, how long does the molecule need to cross the second cell?
:::

::: check chk:f1-08-same-law
The bacterium, the body cell and the nerve all obey the same rule, $t \approx x^2/(2D)$, with the same molecule. Why then is diffusion a good bet in the bacterium and a hopeless one in the nerve?
:::
