---
title: The square root of time
---

Nobody counts the steps of a molecule. The steps are far too many and too quick. We watch a cloud spread and we read a clock. So we must turn the count of steps into a time. If each step takes a fixed sliver of time, then the number of steps grows in step with the time: wait twice as long and the molecule takes twice as many steps. The mean square displacement grows with the number of steps, from the last section, so it grows in step with the time as well.

One number sets how fast. Call it $D$, the [[diffusion-coefficient>]] of the molecule in its surroundings. For a walk along a line the law is

$$ \langle x^2\rangle = 2Dt. $$

Read it plainly. The mean square displacement after a time $t$ is $2D$ times that time. Double the time and you double the mean square. The unit of $D$ must be an area for each second, so that the right side comes out as an area, the same as $\langle x^2\rangle$ on the left. In three dimensions the molecule spreads along three directions at once, and the mean square is three times larger, but the growth is still in step with the time. The next section gives the size of $D$; here we read what this law does to distance.

The mean square grows in step with the time, so a graph of it against time is a straight line through the start, as @fig:f1-08-root-t shows. The typical distance is the square root of the mean square, and a square root does not rise in a straight line. It bends over. Each new slice of distance costs more time than the slice before it.

::: figure fig:f1-08-root-t {fig=f1-08-root-t width=0.8 alt="Two panels that share a horizontal axis of time. The upper panel plots the mean square displacement against time as a straight line rising from the origin, with its slope marked 2D. The lower panel plots the typical distance, the square root of the mean square, against the same time; it rises fast at first and then bends over and flattens, so that reaching twice the distance takes four times the time. A note reads: the mean square is straight, the distance bends."}
The mean square displacement rises in a straight line with time, with slope $2D$ (upper). The typical distance, its square root, bends over (lower): to reach twice as far takes four times as long. The straight line is the simple law; the bend is what it costs you.
:::

Put a number to it and the bend bites.

::: example ex:f1-08-root-t (How far in a second, and in a hundred seconds?)
A small molecule in water has $D \approx \qty{1000}{\micro m^2/s}$ (@sec:the-diffusion-coefficient). After a time of \qty{1}{s} the mean square displacement along one direction is
$$ \langle x^2\rangle = 2Dt = 2 \times \qty{1000}{\micro m^2/s} \times \qty{1}{s} = \qty{2000}{\micro m^2}. $$
The typical distance is its square root, about \qty{45}{\micro m}, a little under the width of a human hair. After \qty{100}{s}, a hundred times as long, the mean square is a hundred times larger, \qty{2e5}{\micro m^2}, and its square root is about \qty{450}{\micro m}. A hundredfold wait buys only a tenfold distance.
:::

This is why the walk feels slow when it has far to go. Over the width of a cell the square root is kind: a short time takes the molecule clear across. Over the width of a finger it is cruel: the molecule would wander for hours. The same walk, the same molecule, the same law. Only the distance changed, and the distance enters as a square.

::: check chk:f1-08-double-time
A molecule's mean square displacement after one second is some value. What is it after two seconds, and after four? By what factor does the *typical distance* grow between one second and four seconds?
:::

::: check chk:f1-08-straight-and-bent
The graph of mean square displacement against time is a straight line, but the graph of typical distance against time bends over. How can both come from the same walk?
:::
