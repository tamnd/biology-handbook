---
title: Exercises
---

Draw a row of boxes or a small map first. A pocket calculator is enough.

::: exercise exr:f5-13-one-more-step {level=1 kind=computation}
Seven boxes in a row hold 0, 0, 0, 100, 0, 0, 0 beetles. In each step a tenth of each box goes to the left and a tenth to the right.

1. Work out two steps.
2. What is the mean square distance after one step, and after two?
3. What is $D$ in boxes squared per step?
:::

::: exercise exr:f5-13-read-the-table {level=1 kind=data}
Use the table of radii in @sec:the-muskrat-draws-a-straight-line.

1. How many kilometres did the edge move from 1909 to 1927, and how many each year?
2. How much land did the muskrats gain each year, on average, from 1909 to 1911, and from 1920 to 1927?
3. Why do your answers to 1 and 2 not contradict each other?
:::

::: exercise exr:f5-13-three-fronts {level=1 kind=computation}
Work out the speed $2\sqrt{rD}$ and the width $\sqrt{D/r}$, with units. All numbers are made up.

1. A moss: $r = 0.5$ per year, $D = 2$ m² per year.
2. An allele: $s = 0.04$ per generation, $D = 25$ km² per generation.
:::

::: exercise exr:f5-13-hill-or-hollow {level=1 kind=context}
The density of a snail along a hedge is 10, 12, 14, 9, 4, 4, 4 in seven boxes. Nobody is born and nobody dies.

1. In which of the five inner boxes will the number rise, in which will it fall, and in which will it stay the same in the next step?
2. In one of the boxes snails pass through all the time and yet the number stays the same. Which one, and in which direction do more of them go?
:::

::: exercise exr:f5-13-units-of-d {level=1 kind=estimation}
A hedgehog wanders so that it is about 300 metres from its start after one night, measured along one direction. Take each night as a new start.

1. Work out $D$ in square metres per night from $2Dt$.
2. How far does it get in 30 nights?
3. Suppose that hedgehogs in truth come back to the same gardens. Is your number for 30 nights then too large or too small, and why?
:::

::: exercise exr:f5-13-halve-the-growth {level=2 kind=computation}
The front of a beetle that eats trees moves 12 kilometres a year. The numbers are made up.

1. Plan A halves the growth rate at the front. How fast does the front move then?
2. Plan B cuts the diffusion coefficient to a quarter, because nobody carries firewood any more. How fast now?
3. Plan C halves the number of beetles in the places that are already full. How fast now, by the formula? In which part of the map should people work?
:::

::: exercise exr:f5-13-judge-the-pair {level=2 kind=context}
Take the third pair of the muskrats, $r = 1.39$ per year and $D = 22.97$ km² per year, and the seen speed of 11.3 km per year.

1. Work out $2\sqrt{rD}$.
2. A friend says: "A perfect fit, so the model is right." What do you want to know about the two numbers first?
3. Suppose that $D$ was found by turning the formula round. What does the fit show then?
:::

::: exercise exr:f5-13-from-front-to-d {level=2 kind=computation}
The front of a made-up shrew moves 6 kilometres a year, and its growth rate is 0.9 per year.

1. Work out $D$.
2. How wide is the front, by $\sqrt{D/r}$?
3. The young shrews that are followed move on average so that $D$ is 2 km² per year. What do you conclude?
:::

::: exercise exr:f5-13-two-cells-by-hand {level=2 kind=computation}
Take the two cells of @sec:spots-from-two-substances with holes for the inhibitor, $m = 1$, and steps of 0.1 hours. Now the start is different: $u = 0$ and $w = 1$ in the left cell. So the left cell has too much of the *inhibitor*.

1. Work out the first two steps.
2. In which cell does the activator win in the end, and why?
:::

::: exercise exr:f5-13-which-wall {level=2 kind=context}
Four walls are placed between the two cells: (a) no holes, (b) holes for both substances alike, (c) holes for the inhibitor only, with $m = 0.3$, (d) holes for the inhibitor only, with $m = 2$.

1. Use the derivation to say for each wall whether a small difference grows.
2. What happens with holes for the activator only? First guess, then work out the rate for $m = 0.1$: the activator loses $0.2u$ and the inhibitor loses nothing through the wall.
:::

::: exercise exr:f5-13-stripes-of-a-tail {level=2 kind=estimation}
A model makes stripes 1.5 millimetres apart, across a body of any size.

1. How many stripes fit on a body 9 millimetres long, and on one of 60 millimetres?
2. On a thin tail that is 1 millimetre wide the same model makes rings, and on the wide body it can make spots. Explain why no spots are possible on the thin tail.
3. Suppose that a cat has the same number of spots as a kitten and as a grown animal. What does this say about the time at which the pattern is made?
:::

::: exercise exr:f5-13-design-a-test {level=2 kind=context}
A small snail spreads along a canal wall. Plan a fair test of $2\sqrt{rD}$.

1. How do you measure $r$, how $D$, and how the speed?
2. Which two results would tell you that the model is wrong?
3. Which assumption worries you most in a canal with boats?
:::

::: exercise exr:f5-13-front-in-a-circle {level=3 kind=derivation}
Muskrats spread in all directions, and not along a line. Far from the start and while there are few of them, their density at the distance $R$ from the start is
$$ N = \frac{N_0}{4\pi D t} \, \mathrm{e}^{\,rt - R^2/(4Dt)}. $$
The first fraction is the thinning of the cloud, and $\mathrm{e}^{rt}$ is the growth.

1. An observer notices the animals when the density reaches a fixed value $N_1$. Take logarithms and solve for $R^2$.
2. Show that $R/t$ comes close to $2\sqrt{rD}$ after a long time.
3. The term with the logarithm of $t$ makes $R$ a little smaller. Is the front then faster or slower than $2\sqrt{rD}$ in the early years?
:::

::: exercise exr:f5-13-nine-times-faster {level=3 kind=derivation}
A long line of cells follows the rules $u - 2w$ and $2u - 3w$. For a wave of stripes let $s = D_u(2\pi/L)^2$ be the rate at which the activator fades by mixing, and let $d = D_w/D_u$. Then the inhibitor fades by mixing at the rate $ds$.

1. Set the inhibitor to rest and show that the difference grows when $(1 - s)(3 + ds) > 4$.
2. Multiply out. For which $s$ is the left side largest?
3. Show that the largest value is above 4 only when $d > 9$.
:::

::: exercise exr:f5-13-smallest-pond {level=3 kind=derivation}
A stretch of shore with the length $L$ is good for a snail, and outside it each snail dies at once. Inside, the density follows @eq:f5-13-edge. Try $N = A(t) \sin(\pi x/L)$, which is zero at both ends.

1. Show that $A$ changes at the rate $r - D\pi^2/L^2$ per head.
2. How long must the shore be so that the snails do not die out? Compare it with $\sqrt{D/r}$.
3. Work it out for $r = 1$ per year and $D = 0.01$ km² per year. What does this say about small nature reserves?
:::
