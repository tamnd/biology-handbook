---
title: Moving things inside
---

A motor is slow. At \qty{1}{\micro m/s} it crosses an ordinary cell in twenty seconds, while a small molecule crosses it by diffusion in a fraction of a second. Fuel is not free, and a step costs ATP. So why does a cell keep motors at all, when diffusion is faster and costs nothing?

The answer is distance. A random walk and a walk with a goal grow with distance in different ways, and that difference decides everything.

## Two ways to cross a distance

Recall the law of [[Chapter 2>]]. By diffusion a molecule covers a distance $L$ in a time that grows with the square of $L$:
$$ t_{\text{diffuse}} = \frac{L^2}{2D}. $$
A motor is different. It walks at a steady speed $v$ in one direction, so the time it needs grows in step with $L$, not with its square:
$$ t_{\text{motor}} = \frac{L}{v}. $$
Over a short distance the square is small and diffusion wins. Over a long distance the square is huge and the motor wins. Somewhere between the two there is a distance where they are equal.

::: derivation der:motor-or-diffusion (The distance where a motor starts to win)
Set the two times equal:
$$ \frac{L}{v} = \frac{L^2}{2D}. $$
Divide both sides by $L$, which is not zero, and multiply by $2D$:
$$ L = \frac{2D}{v}. $$ {#eq:crossover}
Below this distance diffusion is the faster way. Above it the motor is faster, and far above it the motor is the only way that arrives at all.
:::

Put in the numbers for a protein, $D = \qty{10}{\micro m^2/s}$ and a motor at $v = \qty{1}{\micro m/s}$. Then
$$ L = \frac{2 \cdot 10}{1} = \qty{20}{\micro m}, $$
about the width of an ordinary cell. So inside a small cell, diffusion already does the job, and a motor would not help a loose protein. The motor earns its fuel only over longer distances, or when the cargo is so large that its $D$ is tiny. A heavy sac has a far smaller $D$ than a loose protein, so for a sac the crossover distance is short and a motor pays even inside a small cell. @fig:c1-10-motor-or-diffusion sets the two times side by side.

::: figure fig:c1-10-motor-or-diffusion {fig=c1-10-motor-or-diffusion width=0.85 alt="A chart with powers of ten on both axes: distance from 1 micrometre to 1 metre across, and time up. A diffusion line rises two steps for every step across. A motor line rises one step for every step across. The two lines cross at 20 micrometres. At 1 metre the diffusion line reads about 1,600 years and the motor line about 12 days. A drawing of a nerve cell with a long axon lies along the distance axis. A thin crooked arrow marks diffusion and a long smooth arrow marks the motor."}
Time to carry a protein a distance $L$, by diffusion and by a motor at \qty{1}{\micro m/s}. The lines cross at \qty{20}{\micro m}. The crooked arrow is the random walk of [[Chapter 2]], the smooth arrow the motor. Follow both to the length of a nerve cell in your leg.
:::

## The longest cell in your body

The nerve cells that move your foot have their body in your lower back, and a single arm, the axon, that runs all the way to the foot. Such an axon is up to a metre long [@maday2014]. Almost all of its proteins are made in the body, at the far end, yet they are needed along the whole length and at the tip. Here diffusion is not slow. It is hopeless.

::: example ex:c1-10-axon (A metre by wandering, a metre by motor)
A protein has $D = \qty{10}{\micro m^2/s}$, which is \qty{1.0e-11}{m^2/s}, and the axon has $L = \qty{1.0}{m}$. By diffusion,
$$ t = \frac{L^2}{2D} = \qty{5.0e10}{s}, $$
which is about 1,600 years. By motor, at $v = \qty{1.0e-6}{m/s}$,
$$ t = \frac{L}{v} = \qty{1.0e6}{s}, $$
which is about 12 days. The motor turns an impossible crossing into one the cell can wait out. The crossover of @eq:crossover for this protein is \qty{20}{\micro m}, so over a whole metre the motor wins by an enormous margin.
:::

Along the axon the two motors share the work by direction. Kinesin carries fresh cargo out from the body towards the tip, along microtubules that point their plus ends that way. Dynein carries worn parts and messages back from the tip to the body [@maday2014]. The axon is a two-way road, with kinesin on the outward lane and dynein on the return. A drug that takes apart the microtubules cuts both lanes at once, and the tip, farthest from the body, starves first.

::: principle prin:motors-for-distance (Motors are for distance, not for speed) {scope="eukaryotic cells"}
A motor protein is slower than diffusion over a short way, and it costs fuel. Its worth is that its time grows only in step with distance, while the time of diffusion grows with the square of distance. So a cell uses motors where the way is long, or where the cargo is so large that it hardly diffuses at all. Over a short way, for a small molecule, the cell lets diffusion do the work for free.
:::

::: figure fig:c1-10-cargo-walk {fig=c1-10-cargo-walk width=0.8 alt="A wide cell with microtubule rails running from a point near the nucleus out to the edge. On one rail a motor drags a round sac in a straight smooth line towards the edge. Beside it, a free small molecule is drawn with a short crooked path that doubles back on itself and makes little progress. A scale bar reads 5 micrometres."}
In a wide cell a motor drags a sac along a microtubule rail in a straight line, while a free small molecule wanders. For the sac, which hardly diffuses, the motor is the only way across.
:::

So the skeleton of threads is also a road network, and the motors are its traffic, as in @fig:c1-10-cargo-walk. The cell lays microtubule rails from the centre to the edge, and sends sacs out on kinesin and back on dynein. The same trick that carries a protein a metre down your leg also carries the colour sacs that let a fish change its shade, and the pieces a nerve cell needs to pass a signal. Movement inside the cell is the first use of threads and motors. The second use is to move the whole cell, and that is the chase.

::: check chk:c1-10-big-cargo
A loose protein in a cell \qty{15}{\micro m} wide does not need a motor, but a large sac in the same cell does. Use @eq:crossover to explain the difference. What is different about the sac?
:::
