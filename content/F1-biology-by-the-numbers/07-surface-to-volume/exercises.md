---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every ratio, carry a length with it and give the unit, such as per micrometre or per metre. Keep answers to a factor of two, and to a factor of ten where a body is taken as a rough cube.

::: exercise exr:f1-07-cube-and-ball {level=1 kind=computation}
Work the surface, the volume and their ratio, using @eq:f1-07-cube and @eq:f1-07-ball-ratio.

1. A cube has an edge of \qty{3}{\micro m}. Give its surface, its volume and its surface-to-volume ratio.
2. A ball has a radius of \qty{5}{\micro m}. Give its surface-to-volume ratio.
3. Which has more skin for its volume, the cube or the ball? By about what factor?
:::

::: exercise exr:f1-07-cut-the-cube {level=1 kind=computation}
A cube of edge \qty{12}{mm} is cut into small cubes of edge \qty{3}{mm}, with no material lost.

1. How many small cubes are there?
2. By what factor does the total surface grow?
3. Why does the total volume stay the same?
:::

::: exercise exr:f1-07-three-ratios {level=2 kind=computation}
Take each body as a rough cube and use $S/V = 6/L$ from @eq:f1-07-cube-ratio.

1. Give the surface-to-volume ratio of a bacterium, $L = \qty{1}{\micro m}$, in per metre.
2. Give it for a human cell, $L = \qty{20}{\micro m}$, and for a whole person, $L = \qty{1}{m}$.
3. By about what factor does the ratio fall from the bacterium to the person?
:::

::: exercise exr:f1-07-diffusion-times {level=2 kind=computation}
Use the diffusion time of @eq:f1-07-diffusion-time, $t \approx L^2/D$, with $D = \qty{1000}{\micro m^2/s}$ for a small food molecule.

1. How long to cross a bacterium, \qty{1}{\micro m}?
2. How long to cross one of your cells, \qty{20}{\micro m}?
3. How long to cross \qty{1}{cm}? Give the answer in days, and say why a single cell that size cannot feed its middle by diffusion.
:::

::: exercise exr:f1-07-diffusion-limit {level=2 kind=estimation}
A cell burns the food in its volume in a time of about a second to a minute. For diffusion to keep up, the time to cross the cell must be no longer than that.

1. Using $L = \sqrt{D\,t}$ with $D = \qty{1000}{\micro m^2/s}$, find the width of a cell whose crossing time is \qty{1}{s}.
2. Find it for a crossing time of \qty{60}{s}.
3. Most cells are \qty{1}{} to \qty{20}{\micro m} across. Are they inside or outside the limit you found?
:::

::: exercise exr:f1-07-lung {level=2 kind=estimation}
A resting body needs a gas-exchange surface of about \qty{130}{m^2}, and the air space of the lungs is about \qty{6}{L} (@est:f1-07-lung).

1. Take the air space as a ball. Work out the surface of a smooth ball of volume \qty{6}{L}.
2. By what factor must folding raise the surface to reach \qty{130}{m^2}?
3. In one sentence, say how the lung makes up that factor.
:::

::: exercise exr:f1-07-heat {level=2 kind=context}
A mouse, \qty{5}{cm} across, and an elephant, \qty{3}{m} across, both keep a warm body.

1. Give the surface-to-volume ratio of each, as a rough cube, and the factor between them.
2. Which loses heat faster for its weight, and by about what factor?
3. Say why there is a smallest warm-blooded animal but no equally sharp smallest cold-blooded one.
:::

::: exercise exr:f1-07-potato {level=3 kind=data}
Carry out @lab:f1-07-potato-cubes and report your work.

1. Give the depth of the coloured rim on each of the three cubes, and note the control cubes in plain water.
2. With your rim depth $x$, work out the coloured share $1 - ((a - 2x)/a)^3$ of each cube, for $a = \qty{1}{}$, \qty{2}{} and \qty{3}{cm}.
3. In one sentence, say how the result shows the surface-to-volume ratio of @sec:surface-over-volume in a bowl.
:::

::: exercise exr:f1-07-fermi-surface {level=3 kind=estimation}
Estimate the total surface of all the cells in your body, and compare it with the area of your skin. You will need the number of cells in a body, about \qty{3e13}{} from Chapter 4, and the size of a cell, about \qty{20}{\micro m}. Take a cell as a rough cube. Where a factor is unsure, guess it with a low and a high limit and take their [[geometric-mean|geometric mean]]. Give your working as a chain of powers of ten and the answer as an order of magnitude. This is a [[fermi-estimate|Fermi estimate]] of the kind you met in Chapter 3. Your skin is about \qty{2}{m^2}.
:::
