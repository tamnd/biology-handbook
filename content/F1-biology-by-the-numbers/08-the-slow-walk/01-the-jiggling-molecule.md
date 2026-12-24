---
title: The jiggling molecule
---

Follow one molecule in water. It drifts a short way, is struck by a neighbour, changes course, is struck again, and carries on. Each push comes from a water molecule too small to see, and the pushes do not agree. At one instant a few more strike from the left than the right, so the molecule moves right; a moment later the imbalance points elsewhere. The molecule has no sense of direction and no engine of its own. Its path is a [[random-walk>]]: a chain of short steps, each in a direction set by chance, with no memory of the step before.

You can play the walk with a coin. Stand on a line at zero. Heads is one step right, tails is one step left. Flip ten times and mark where you stop. Then start again at zero. After a few rounds two things stand out. You stop on the right about as often as on the left, so there is no drift one way. And you almost never end a full ten steps from the start. The steps cancel more often than they add.

The spread you get is [[diffusion>]]: a spread that comes from random motion and from nothing else. Put a drop of ink in still water and it widens into a soft cloud, with no current to carry it. Each ink molecule is walking the coin walk in three dimensions, and the cloud is the crowd of walks seen at once. The ink does not push outward. It has no force to push with. It spreads because there are more ways to be spread out than to stay in a point.

## Where is the molecule after many steps?

Ask where one walker ends and no one can say. Chance decides each step. But ask where a large crowd of walkers ends, on average, and the question has a clean answer. The plain average of the end places is no help: the walkers spread evenly to the left and the right, so the pluses and minuses cancel and the mean is zero. The mean says the crowd stays centred on the start, which is true and tells you nothing about the spread.

So measure the spread another way. Square each walker's distance from the start first, because a square is never negative, and then take the mean. This is the [[mean-square-displacement>]], written $\langle x^2\rangle$. It grows as the walk goes on, and it is the right measure of how far the crowd has got. The typical distance of a walker from the start is the square root of it.

@fig:f1-08-random-walk shows a crowd of walkers after 1, 4 and 16 steps. Watch the cloud grow. Four times the steps does not make it four times as wide. It makes it twice as wide. Sixteen times the steps makes it four times as wide. The width grows as the square root of the number of steps, because the mean square grows in step with the number of steps and the width is its square root.

::: figure fig:f1-08-random-walk {fig=f1-08-random-walk width=0.95 alt="Three round panels side by side, each showing many thin crooked paths that all start at a central dot. In the first panel, after 1 step of time, the ends form a tight ring close to the centre. In the second, after 4 steps, the ends form a cloud about twice as wide. In the third, after 16 steps, the cloud is about four times as wide as the first. Sixteen times the steps makes the cloud four times as wide, not sixteen times, because the width grows as the square root of the number of steps."}
Many molecules walking at random from one start, after 1, 4 and 16 steps of time. Sixteen times the steps gives a cloud only four times as wide, because four is the square root of sixteen. One path is drawn darker: see how often it crosses its own track and doubles back.
:::

The square-root growth is the whole surprise of the chapter, told in pictures. A walker that has taken a hundred steps is, on average, only ten step-lengths from where it began, not a hundred. The walk wastes most of its effort treading old ground. The next section turns this count of steps into a count of seconds.

## How do we know the grains are kicked by molecules?

Einstein gave the theory in 1905, but a theory is not a measurement. The test came from Jean Perrin, who watched single grains tremble and turned their wandering into a count of the molecules too small to see.

::: evidence ev:f1-08-perrin (Do unseen molecules drive the jiggle?)
*Question.* Is the trembling of a suspended grain the random walk that Einstein's theory describes, driven by collisions with molecules?

*Method.* Perrin made grains of gamboge resin all of one size, watched them through a microscope, and marked the position of a grain at equal beats of a clock. He measured how far the grains wandered from their start over a set time, for many grains [@perrin1909].

*Control.* He checked the result against the size of the grains and the temperature of the water, which the theory also ties to the wandering. He also checked it against other roads to the same count, such as the thinning of the grains with height.

*Result.* The mean square of the wandering grew in step with the time, as the random walk requires. From the size of the wander Perrin found the number of molecules in a mole, about $6 \times 10^{23}$, and the several methods agreed [@perrin1909].

*Rules out.* It rules out that the jiggle is a current, a tremor of the stage, or an effect of life. The grain is knocked about by molecules, and the molecules are real and countable.

*Open.* The grains Perrin watched are far larger than a protein. So the measured number is the molecular count, not the diffusion coefficient of a small molecule inside a cell, which is measured another way.
:::

::: check chk:f1-08-coin-walk
You play the coin walk and end three steps to the right. A friend says the coin was biased towards heads. Is the friend right? What would you need to see across many rounds to call the coin biased?
:::

::: check chk:f1-08-why-square
The plain average of the end places of a crowd of random walkers is zero, yet the walkers spread out. Why does squaring each distance before taking the mean give a measure that is not zero?
:::
