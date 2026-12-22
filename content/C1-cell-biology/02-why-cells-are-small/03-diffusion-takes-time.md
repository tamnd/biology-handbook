---
title: Diffusion takes time
---

Put a drop of food colour on a cup of clear jelly. After an hour the colour is a thin blue layer. Come back after four hours, and you would expect a layer four times as thick. It is only about twice as thick. The colour did not run out of force, because it never had any. Each dye molecule is knocked about by the water, and it has no idea where "down" is.

That is [[diffusion>]]: a spread that comes from random motion and from nothing else. Inside a cell, most small things move in this way. To see how far random motion goes, we follow one molecule.

## The walk of one molecule

Play it with a coin. Start on a line at 0. Heads is one step to the right, tails is one step to the left. Make ten steps, and write down where you stop. Then begin again at 0. After a few rounds you see two things: you stop on the right as often as on the left, and you are almost never 10 steps away.

@fig:walkers shows the same game in a plane, played by a computer for twenty molecules in a cell.

::: figure fig:walkers {fig=c1-02-walkers width=1 alt="Three round cells side by side, each with 20 thin crooked paths that start at the centre. After 1 step the ends form a small ring. After 10 steps they lie in a small cloud. After 100 steps the cloud is about ten times as wide as the first ring, not a hundred times."}
Twenty molecules after 1, 10 and 100 steps, simulated. A hundred times the steps gives a cloud only about ten times as wide. The coloured path is one molecule: see how often it crosses its own way.
:::

::: model mod:random-walk (A random walk)
A molecule goes from place to place in steps. We assume four things. The steps have a finite mean square, $\ell^2$. They are independent: a step does not know the steps before it. All steps follow the same law of chance. And the mean step is zero, so there is no current and no pull. The model leaves out walls, obstacles and partners that hold the molecule. It fails where the molecule is carried.
:::

Such a path is a **random walk**. Where is the molecule after $n$ steps? Nobody can say for one molecule. But for a crowd of them we can say how far they are on average. A plain average of the places is no help: right and left cancel, so it is zero. So we square each distance first, because a square is never negative. The mean of the squares is the **mean square displacement**, written $\langle x^2\rangle$.

Now watch what happens after two steps, $x_1$ and $x_2$. Multiply out the square:

$$ (x_1+x_2)^2 = x_1^2 + x_2^2 + 2x_1x_2. $$

With a coin, the last term is $+2$ when both steps go the same way and $-2$ when they do not. Each happens half of the time, so its mean is zero. @fig:step-sum shows all four cases. Only the squares are left, one for each step.

::: figure fig:step-sum {fig=c1-02-step-sum width=0.8 alt="A table of pictures with four rows, one for each result of two coin steps. Right right ends at 2, right left at 0, left right at 0, left left at minus 2. The squares of the ends are 4, 0, 0 and 4, and their mean is 2."}
All four walks of two steps. Take the mean of the squares in the last column: $(4+0+0+4)/4 = 2$. Two steps give 2.
:::

::: theorem thm:random-walk-msd (Squares add up)
In the model of @mod:random-walk, the mean square displacement after $n$ steps is $n$ times the mean square of one step:
$$ \langle x^2\rangle = n\,\ell^2. $$
:::

::: proof
Write the place after $n$ steps as the sum of the steps, and square it. The result has the square of each step, and twice the product of each pair of different steps. Two different steps are independent and each has the mean zero, so the mean of their product is zero. The $n$ squares stay, and each has the mean $\ell^2$.
:::

::: corollary cor:unit-step-walk (Steps of length one)
When each step has the length 1, the mean square displacement after $n$ steps is $n$.
:::

So a hundred steps take you, in this sense, only as far as ten steps in a straight line: $\sqrt{100} = 10$. @fig:msd-line shows it for a crowd of walkers.

::: figure fig:msd-line {fig=c1-02-msd-line width=0.75 alt="Mean square displacement against the number of steps, from 0 to 200. The simulated points lie on a straight line with the slope 1. A second small panel shows the typical distance, which bends over like a square root."}
Mean square displacement for 4,000 simulated walkers with steps of length 1, with the line of @cor:unit-step-walk. In the small panel is the square root, the typical distance. It bends: each new unit of distance costs more steps than the last.
:::

::: proposition prop:steps-to-cross (Steps to cross)
The mean square displacement of the walk reaches $L^2$ when $n \ge (L/\ell)^2$. So a distance of 100 step lengths needs 10,000 steps.
:::

## From steps to seconds

Nobody counts the steps of a molecule. We watch a cloud spread, and we use a clock. If each step takes the time $\tau$, then after the time $t$ there are $n = t/\tau$ steps. So $\langle x^2\rangle$ grows in step with $t$, and one number says how fast. This number is the **diffusion coefficient** $D$ of the molecule in its medium. Its unit is an area for each second.

::: corollary cor:diffusion-law (The law of diffusion)
Let each step take the time $\tau$, in a space with $d$ dimensions, and let $D = \ell^2/(2d\tau)$. Then after the time $t$
$$ \langle x^2\rangle = 2dDt. $$
:::

Along a line, $d = 1$. In a cell a molecule moves in all directions, so $d = 3$. The factor $2d$ is there by custom, so that the same $D$ serves along a line, in a flat membrane and in space.

$D$ is measured, not calculated from the walk. Three things make it small: a large molecule, a thick medium and a crowded one. Take a jellyfish protein that glows green, called GFP. In salt water it has a $D$ of \qty{87}{\micro m^2/s}, and in the cytoplasm of a hamster cell about \qty{27}{\micro m^2/s} [@swaminathan1997]. In the bacterium *Escherichia coli* it has only \qty{7.7}{\micro m^2/s} [@elowitz1999]. We use \qty{10}{\micro m^2/s} as a round number for a protein in a cell [@milo2015]. Oxygen is far smaller, and in water it has about \qty{2000}{\micro m^2/s} [@kihara2014].

::: derivation der:crossing-time (The time to cross a distance)
When has the crowd gone the distance $L$? Put $L^2$ in the place of $\langle x^2\rangle$ in @cor:diffusion-law:
$$ L^2 = 2dDt. $$
Divide by $2dD$:
$$ t = \frac{L^2}{2dD}. $$ {#eq:crossing-time}
:::

This is the **diffusion time** of the distance $L$. From one side of a cell to the other, count one direction only: $t = L^2/(2D)$. From the centre of a ball out to its surface, all three directions count: $t = r^2/(6D)$. For the ball, a longer calculation gives exactly this value for the mean time at which a molecule first touches the surface. It is a mean. Some molecules need far less time and some far more.

::: theorem thm:crossing-time-square (Ten times as far, a hundred times as long)
Let the diffusion time of the length $L$ be $t$. With the same $D$ and the same number of dimensions, the diffusion time of the length $kL$ is $k^2t$.
:::

## The answer to your guess

Take out the paper with your predictions. Here is the protein at the centre of the two cells.

::: example ex:leave-cell (Half a second or an hour)
The protein has $D = \qty{10}{\micro m^2/s}$. In the small cell, $r = \qty{5}{\micro m}$, so
$$ t = \frac{r^2}{6D} = \qty{0.42}{s}. $$
In the large one, $r = \qty{500}{\micro m}$, so
$$ t = \frac{r^2}{6D} = \qty{4170}{s}. $$
That is 69 minutes. The radius is $100$ times as large, and the time is $100^2 = 10000$ times as long.
:::

::: proposition prop:leave-cell-numbers (Two sizes of cell)
With $D = \qty{10}{\micro m^2/s}$, the time $r^2/(6D)$ is between 0.41 and 0.42 seconds for $r = \qty{5}{\micro m}$, and more than 3,600 seconds for $r = \qty{500}{\micro m}$.
:::

Did you choose 50 seconds? It is the natural guess: a hundred times the distance, a hundred times the time. That is how walking works, and driving, but not wandering. @fig:crossing-times lets you read the time for any size.

::: figure fig:crossing-times {fig=c1-02-crossing-times width=0.9 alt="A chart with powers of ten on both axes: distance from 1 micrometre to 1 metre, and time from a ten-thousandth of a second to ten thousand years. Two parallel lines rise two steps for each step across, one for oxygen and one, higher, for a protein. Marks on the time axis read one second, one hour, one day and one year. Marks on the distance axis read a bacterium, a body cell, a frog egg and a nerve cell."}
Time to diffuse a distance $L$ along one direction, $L^2/(2D)$, for oxygen in water and for a protein in a cell. Each step to the right costs two steps up. Read off the time for the protein at \qty{10}{\micro m} and at \qty{1}{mm}.
:::

At the size of a bacterium, diffusion is a fast and free delivery service. At the size of a frog egg it is slower than most of what a cell must do. No wall stands between the two. The same law, with the same molecule, turns from quick to hopeless.

::: simulation sim:crossing (Molecules that cross a cell) {sim=crossing}
Four thousand molecules walk at random until they have gone the length of the cell. The program counts the steps and turns them into seconds for oxygen, sugar and a protein, in cells from *Escherichia coli* to a frog egg. It checks that the mean time agrees with $L^2/(2dD)$. It leaves out membranes, obstacles, partners that bind, streams and motors. Change it: make the cell ten times larger, and see the time grow a hundred times. Then add a small pull to one side, and see what happens to the square. Look at the slowest 5 percent of the molecules too: a cell must often wait for them.
:::

## How do we know?

How can anyone measure the walk of a protein in a bacterium two micrometres long? You make the proteins glow, and you put out the light in one half of the cell. @fig:elowitz-strip shows the steps.

::: figure fig:elowitz-strip {fig=c1-02-elowitz-strip width=1 alt="Four panels of one rod-shaped cell. First, the whole rod glows green. Second, a laser spot covers one end. Third, that end is dark. Fourth, the glow is even again over the whole rod, but weaker."}
The method of @ev:protein-in-coli in four steps. The proteins at one end lose their glow for good. What brings the light back is new proteins that wander in from the other end.
:::

::: evidence ev:protein-in-coli (How fast does a protein move in a living bacterium?)
*Question.* What is the diffusion coefficient of a protein inside a living cell?

*Method.* *Escherichia coli* cells made green fluorescent protein. A laser destroyed the glow at one end of the cell. A camera then recorded how the glow became even again, and a fit of the law of diffusion gave $D$ for each cell.

*Control.* The laser could heat or harm the cell. So the same cells were measured in a second way, where a flash turned the glow of the protein on at one place. In 34 cells the two values of $D$ agreed: their ratio was 1.1, with an error of 0.15.

*Result.* In 120 cells $D$ was \qty{7.7}{\micro m^2/s}, with a standard deviation of 2.5 between cells. A larger protein, with a mass of 72 kilodaltons in place of 27, had only \qty{2.5}{\micro m^2/s} [@elowitz1999].

*Rules out.* It rules out that proteins move in this cell as freely as in water, where $D$ is about ten times as large.

*Open.* One number for the whole cell does not say what slows the protein: crowding, short stops at partners, or both. It holds for one strain and one kind of protein.
:::

::: check chk:sugar-cube
A molecule needs \qty{0.1}{s} to diffuse across a cell. How long does it need across a cell that is five times as wide?
:::

::: check chk:mean-zero
The mean place of a crowd of random walkers stays at zero. Yet the crowd spreads. How can both be true?
:::

::: check chk:hot-pan
A friend says: "Diffusion is slow, so cells cannot use it." What is missing in this sentence?
:::
