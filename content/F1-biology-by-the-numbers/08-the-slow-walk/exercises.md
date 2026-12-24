---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Give every time and distance with its unit, and ask of each answer: is the distance short enough for diffusion, like the width of a cell, or long enough to need a pump, like the length of a nerve? Take a small molecule in water as $D \approx \qty{1000}{\micro m^2/s}$ and a protein in a cell as $D \approx \qty{10}{\micro m^2/s}$ unless a problem says otherwise.

::: exercise exr:f1-08-square-factors {level=1 kind=computation}
A small molecule crosses a cell of one width in \qty{0.05}{s}.

1. How long does it need to cross a cell of twice the width?
2. Of three times the width?
3. Of ten times the width?
:::

::: exercise exr:f1-08-true-false {level=1 kind=context}
For each statement, say whether it is true or false, and correct the false ones in one line.

1. For a random walk, twice the distance takes twice the time.
2. The diffusion coefficient has units of an area for each second.
3. A molecule diffuses towards the place where it is needed.
4. Across a bacterium, a small molecule diffuses in less than a thousandth of a second.
:::

::: exercise exr:f1-08-crossing-time {level=1 kind=computation}
A small molecule, with $D = \qty{1000}{\micro m^2/s}$, wanders across a distance of \qty{10}{\micro m}.

1. Use $t = x^2/(2D)$ to find the diffusion time.
2. Is this longer or shorter than the time to cross a \qty{1}{\micro m} bacterium, and by what factor?
:::

::: exercise exr:f1-08-what-is-d {level=1 kind=context}
The diffusion coefficient $D$ of a molecule depends on the molecule and on its surroundings.

1. Name two things about the molecule or its medium that make $D$ larger.
2. Name two that make $D$ smaller.
3. Why must the unit of $D$ be an area for each second, and not a speed?
:::

::: exercise exr:f1-08-name-the-walk {level=1 kind=context}
A crowd of molecules starts at one point and walks at random.

1. Why is the plain average of their positions still at the start, even after a long time?
2. Why does the mean square displacement grow, even though the plain average does not?
3. What simple relation links the mean square displacement to the time?
:::

::: exercise exr:f1-08-root-table {level=2 kind=computation}
A small molecule has $D = \qty{1000}{\micro m^2/s}$. The typical distance it wanders in a time $t$ is the square root of $2Dt$.

1. Find the typical distance after \qty{1}{ms}, after \qty{1}{s}, and after \qty{100}{s}.
2. The time grew by a factor of a hundred thousand from first to last. By what factor did the distance grow?
3. In one line, say why the distance grows so much more slowly than the time.
:::

::: exercise exr:f1-08-protein-in-cell {level=2 kind=computation}
A protein, with $D = \qty{10}{\micro m^2/s}$, crosses a body cell \qty{20}{\micro m} wide.

1. Find the diffusion time.
2. A small molecule, with $D = \qty{1000}{\micro m^2/s}$, crosses the same cell. Find its time.
3. By what factor is the protein slower, and why?
:::

::: exercise exr:f1-08-oxygen-tissue {level=2 kind=estimation}
Oxygen in water has $D \approx \qty{2000}{\micro m^2/s}$. In your tissues the small blood vessels sit about \qty{50}{\micro m} apart.

1. Estimate the time for oxygen to diffuse \qty{50}{\micro m}, from a vessel to the cells between.
2. Is that fast enough to keep the cells supplied moment to moment?
3. Say why the vessels must be close together, and what sets how far apart they can be.
:::

::: exercise exr:f1-08-derive-rule {level=2 kind=derivation}
Show, step by step, how the diffusion time follows from the law of the walk.

1. Start from $\langle x^2\rangle = 2Dt$ for a walk along one direction. In words, what does each side mean?
2. A molecule has gone a distance $x$. Put $x^2$ for the mean square displacement and solve for the time $t$.
3. From your result, if the distance is made $k$ times larger, by what factor does the time grow?
:::

::: exercise exr:f1-08-crossover {level=2 kind=estimation}
A cell can move a protein either by letting it diffuse, with $D = \qty{10}{\micro m^2/s}$, or by carrying it on a motor at a steady \qty{1}{\micro m/s}. The diffusion time of a distance $x$ is $x^2/(2D)$, and the motor time is $x/v$.

1. Set the two times equal and solve for the distance $x$ at which they match.
2. Below that distance, which is quicker, and above it, which?
3. Say in one line why a cell uses diffusion for short hops and motors for long ones.
:::

::: exercise exr:f1-08-knows-nothing {level=2 kind=context}
A textbook says "oxygen moves into the cell because the cell needs it".

1. What is wrong with this sentence, in terms of what a molecule can and cannot sense?
2. Rewrite it so that it is true, using the idea of a random walk and of taking molecules up.
3. Why does the correct version still give a net flow of oxygen into the cell?
:::

::: exercise exr:f1-08-nerve {level=3 kind=estimation}
A nerve cell runs \qty{1}{m} from the spine to the foot. It must send proteins the whole length.

1. Estimate the time to send a protein ($D = \qty{10}{\micro m^2/s}$) the full metre by diffusion. Give the answer in years.
2. A motor carries it at \qty{1}{\micro m/s} instead. Estimate that time, in days.
3. Explain, in terms of how each time grows with distance, why the motor wins by so much over a metre but would not be worth it over a micrometre.
:::

::: exercise exr:f1-08-max-cell {level=3 kind=estimation}
A cell feeds and signals by diffusion across its own width, and it needs a small molecule to cross in no more than about \qty{1}{s} to keep up with its work.

1. With $D = \qty{1000}{\micro m^2/s}$, find the width that takes \qty{1}{s} to cross.
2. Your body cells are about \qty{20}{\micro m} across. How does that compare with your answer, and what does the comparison tell you?
3. Giant cells do exist, such as a nerve or a frog egg. Say, using the chapter, what such a cell must do that an ordinary small cell need not.
:::

::: exercise exr:f1-08-food-colour-lab {level=3 kind=data}
Carry out @lab:f1-08-food-colour and report your work.

1. Give the depth of water, the size of drop, and all three times for each glass, not only their mean.
2. State whether the warm glass spread faster than the cold, and by about what factor, as an honest range from your lowest to your highest.
3. Name one current you could not fully stop, and say how you told the slow creep of diffusion apart from the fast swirl of a flow.
:::
