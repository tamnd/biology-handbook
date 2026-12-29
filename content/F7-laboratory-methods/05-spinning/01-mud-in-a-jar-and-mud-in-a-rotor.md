---
title: Mud in a jar, and mud in a rotor
---

Look again at the jar on the table. The sand came down while you watched. The finest grains hang in the water the next morning. Yet one bit of quartz has the same density as another. So it is not density that sorts the mud. It is size.

## Three forces on one grain

Follow one grain in still water. Three forces act on it, as @fig:f7-05-settling shows.

Its *weight* pulls down. *Buoyancy* pushes up: the water carries the grain with a force equal to the weight of the water that the grain pushed aside. What is left of the weight depends on the *difference* of the two densities. A grain that is as dense as water has nothing left and hangs still.

The third force is *drag*, the resistance of the water. It acts against the motion, and it grows with the speed. So the grain gets faster only until the drag equals what is left of the weight. Then the sum of the forces is zero, and the grain goes on at a steady speed. For a grain of dust this happens in less than a thousandth of a second.

::: figure fig:f7-05-settling {fig=f7-05-settling width=1 alt="Panel a: a round grain with a long arrow down, the weight, and two shorter arrows up, buoyancy and drag. Panel b: a column of water with three grains that started together. The smallest has sunk 1 step, the grain of twice the width 4 steps, and that of three times the width 9 steps."}
(a) A grain that sinks at a steady speed. The arrows up are together as long as the arrow down. The lengths are those of quartz in water. (b) Three grains of quartz with widths of 1, 2 and 3, some time after a common start. They have sunk 1, 4 and 9 steps.
:::

## The rule in symbols

How large is the drag? A ball of width $d$ that moves slowly with the speed $v$ through a liquid feels the drag $3\pi\eta d v$. This is the rule of Stokes. The letter $\eta$ is the viscosity of the liquid. Honey has a large one. The rule holds for a smooth flow. In water this means grains thinner than about a tenth of a millimetre.

::: derivation der:f7-05-settling-speed (The speed of a grain that settles) {lean="none: algebra with the rule of Stokes, a physical law"}
The grain is a ball of width $d$ and density $\rho_\mathrm{p}$, in a liquid of density $\rho$. A ball of width $d$ has the volume $\frac{\pi}{6}d^3$. What is left of its weight after buoyancy is
$$ F = \frac{\pi}{6}d^3(\rho_\mathrm{p} - \rho)g. $$
At a steady speed the drag is as large as this force:
$$ 3\pi\eta d v = \frac{\pi}{6}d^3(\rho_\mathrm{p} - \rho)g. $$
Divide both sides by $3\pi\eta d$. One factor $d$ of the three goes away:
$$ v = \frac{(\rho_\mathrm{p} - \rho)g\,d^2}{18\eta}. $$ {#eq:f7-05-settling-speed}
:::

Read @eq:f7-05-settling-speed in words. The weight that is left grows with the cube of the width, and the drag with the width only. The quotient keeps a square. Twice the width gives four times the speed. Ten times the width gives a hundred times the speed. The difference of the densities enters only once: twice the difference gives twice the speed.

::: example ex:f7-05-one-grain (One grain of silt)
A grain of quartz is \qty{10}{\micro m} wide. Quartz has a density of \qty{2650}{kg/m^3} [@uliana2025], so it is \qty{1650}{kg/m^3} denser than water. The viscosity of water at 20 °C is about \qty{1.0e-3}{Pa s} [@huber2009]. How fast does the grain sink?
$$ v = \frac{(\qty{10}{\micro m})^2 \times \qty{1650}{kg/m^3} \times \const{g}}{18 \times \qty{1.0e-3}{Pa s}} = \qty{9.0e-5}{m/s}. $$
This is \qty{0.09}{mm} in a second. Ten centimetres of water take it $100/0.09 = 1111$ seconds, or about 18.5 minutes. A grain of twice the width needs a quarter of this time, less than five minutes. A grain of a tenth of the width needs a hundred times as long, 31 hours.
:::

::: estimate est:f7-05-jar-times (Which grains fall in a minute, in two hours, in two days?)
A leaflet for gardeners says: sand is down after 1 minute, silt after 2 hours, clay after 48 hours [@clemsonjar]. Which widths does this mean for \qty{10}{cm} of water? Solve @eq:f7-05-settling-speed for the width, with the speed as depth over time. For one minute the numbers give
$$ d = \sqrt{\frac{18 \times \qty{1.0e-3}{Pa s} \times \qty{0.10}{m}}{\qty{1650}{kg/m^3} \times \const{g} \times \qty{60}{s}}} = \qty{43}{\micro m}. $$
Two hours are 120 times as long, so the width is smaller by a factor of $\sqrt{120} = 11$, about \qty{4}{\micro m}. Two days give \qty{0.8}{\micro m}. Clay has much finer grains too. They stay up far longer.
:::

## From a jar to a rotor

A cell is a bag of small things. A mitochondrion is about a micrometre wide, and only a little denser than the water round it. In a jar it would need months to reach the bottom, and it would rot on the way. But one letter of @eq:f7-05-settling-speed is in our hands: we can put something larger in the place of $g$.

::: definition def:f7-05-centrifugation (Centrifugation) {lean="none: the name of a laboratory method"}
**Centrifugation** separates the parts of a mixture by turning it quickly round an axis. The parts move through the liquid away from the axis, each with its own speed, until they reach the end of the tube or a place where they are as dense as the liquid.
:::

The part that holds the tubes and turns is the *rotor*. The lump at the end of the tube is the *pellet*, and the liquid above it is the *supernatant*. This book calls it the clear liquid, though it is full of molecules that you cannot see.

What does a spin measure? It measures how fast something moves through this liquid. To go from there to "these are mitochondria", you must assume that nothing else moves as fast. But a large thing of low density and a small thing of high density can have the same speed. So the label of a tube is a guess until somebody tests the content. @sec:pellets-in-four-spins and @sec:was-the-fraction-pure do this.

::: lab lab:f7-05-mud-in-five-jars (Sand, silt and clay in five jars) {kind=home kit=kitchen adult=true hazard=1 minutes=150 days=1 replicates=5 control="a sixth jar with water and no soil" people=none organisms=""}
*Question.* How well do five scoops of the same soil agree about its share of sand?

*You need* six equal tall jars of clear plastic with lids, garden soil without stones, water, a ruler, a pen, a spoon and a clock.

*Predict first.* When can you read print through the water: after 1 minute, 10 minutes or 2 hours?

1. Mix the soil well. Put the same number of level spoons in five jars. The sixth jar, the control, gets no soil.
2. Fill all jars with water to the same height. Close the lids.
3. Shake a jar until no lump is left. Set it down and start the clock.
4. Mark the top of the layer after 1 minute, and again after 2 hours. Do the same with each jar.
5. Hold a line of print behind each jar, the control too, and write down whether you can read it.

| Jar | Layer after 1 minute (mm) | Layer after 2 hours (mm) | Sand, as a share of the second layer | Print can be read? |
| --- | --- | --- | --- | --- |
| 1 | | | | |

*What to report.* The mean share of sand and the range of the five jars. Say why a share of what has settled after 2 hours is too high for the whole soil. Five scoops from one bucket tell how well you scoop, and not how the garden differs from place to place.

::: safety
Work with an adult. Wear gloves when you have a cut on your hand, and wash your hands with soap at the end. Empty the jars outdoors on the same day, and do not keep them: nothing is grown here. Do not shake glass.
:::
:::

::: check chk:f7-05-same-speed
Two balls sink in the same water. Ball A is twice as wide as ball B, and its density is \qty{100}{kg/m^3} above that of the water. How much denser than water must ball B be to sink as fast as A?
:::
