---
title: Growth joins the mixing
---

Go back to the row of boxes, now with muskrats in place of snails. Each box is a stretch of river with room for 100 animals. The first box is full, all the others are empty, and to the left of the first one there is a wall.

In each step two things happen, one after the other:

1. *Growth.* A box with $N$ animals gets $0.5 \, N \, (1 - N/100)$ more. This is [[logistic-growth>]], which Chapter 4, Limits to growth, tells in full: a small number grows by half in a step, and a full box does not grow at all.
2. *Mixing.* A quarter of each box goes to each side. At the wall, the quarter that would go to the left stays.

Do two steps by hand. In step 1 the full box does not grow. Then a quarter of it goes to the right: 75 and 25. In step 2 the 75 grow to 84.4 and the 25 grow to 34.4. Mixing then leaves $0.75 \times 84.4 + 0.25 \times 34.4 = 71.9$ in the first box and $0.25 \times 84.4 + 0.5 \times 34.4 = 38.3$ in the second.

| Step | Box 1 | Box 2 | Box 3 | Box 4 | Box 5 | Box 6 | Box 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 75.0 | 25.0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 71.9 | 38.3 | 8.6 | 0 | 0 | 0 | 0 |
| 3 | 74.0 | 48.7 | 18.8 | 3.1 | 0 | 0 | 0 |
| 5 | 82.5 | 66.8 | 40.9 | 17.0 | 4.1 | 0.4 | 0 |
| 8 | 93.3 | 86.7 | 71.6 | 49.1 | 25.8 | 9.7 | 2.4 |

With the snails the middle box lost all the time. Here the boxes behind fill up again, and the edge moves on. A box is half full at step 3 in the second place, and at step 8 in the fourth.

## The equation

The density at a place changes for two reasons, and the changes add up:

$$ \frac{\partial N}{\partial t} = \underbrace{D \, \frac{\partial^2 N}{\partial x^2}}_{\text{moving}} + \underbrace{rN\left(1 - \frac{N}{K}\right)}_{\text{births and deaths}}. $$ {#eq:f5-13-fisher}

Here $r$ is the growth rate per head where there are few animals, and $K$ is the density at which births and deaths are in balance.

::: definition def:f5-13-reaction-diffusion (Reaction-diffusion equation) {lean="none: a name for a kind of model, not a statement of mathematics"}
A **reaction-diffusion equation** says how a density changes in time at each place: by diffusion from place to place, and by a rule for what is made and lost at the place itself.
:::

The word *reaction* comes from chemistry. For animals it means birth and death. The rule at the place is a [[rate-equation]] of the kind that Chapter 3, Rates of change, writes for a single box. So each place on the map is one box, and diffusion ties the boxes together.

Test the equation where you know the answer.

- *Nobody moves*, $D = 0$. Each place grows by the [[logistic-equation]] of Chapter 4, whatever its neighbours do.
- *Nobody is born and nobody dies*, $r = 0$. What is left is the diffusion of @mod:f5-13-diffusion.
- *The density is the same everywhere.* Then there is no bend, and the map grows like one well-mixed pond.

@fig:f5-13-front shows what a computer finds between these cases, with $r = 1.1$ per year and $D = 27.5$ square kilometres per year. Behind the edge the land is full, in front it is empty, and between them runs a slope of about the same shape in each picture.

::: figure fig:f5-13-front {fig=f5-13-front width=1 alt="Density as a share of the limit, from 0 to 1, against the distance along a line from 0 to 280 km. Five curves of the same S-shape, high on the left and falling to zero, stand one behind the other for the years 5, 10, 15, 20 and 25. They cross one half at 38, 86, 138, 190 and 244 km. A dashed line marks one half."}
A front at five times, worked out by a small computer program from @eq:f5-13-fisher with $r = 1.1$ per year and $D = 27.5$ km² per year. At the start the first 5 kilometres are full. The numbers are chosen to fit the muskrat, and no muskrat was counted for this picture.
:::

## A gene that walks

In 1937 Ronald Fisher asked about a *gene* [@fisher1937]. An allele is one of the versions of a gene, the [[allele>]] of Volume G1. People, mice or snails live along a coast, and at one point of it a new allele appears that gives its carriers a small advantage. How does it travel?

Let $p$ be the share of the new allele at a place. Parents and young move a little in each generation. That is the first part of the equation. And where both alleles meet, the better one gains by [[natural-selection>]]. This is the second part:

$$ \frac{\partial p}{\partial t} = D \, \frac{\partial^2 p}{\partial x^2} + s\,p(1-p). $$

Here $s$ is the advantage in one generation. If all or none have the allele, $p(1-p)$ is zero, for then there is nothing to choose from. With $p = N/K$ and $s = r$ this is @eq:f5-13-fisher again. The allele invades the other allele, as the muskrat invades empty land.

In the same year three mathematicians in Moscow, Andrei Kolmogorov, Ivan Petrovsky and Nikolai Piskunov, took up the same question. They proved what such an equation does in the long run [@kolmogorov1937].

::: check chk:f5-13-one-box-by-hand
Work out box 3 of the table at step 3. It has 8.6 before the step, box 2 has 38.3 and box 4 has 0.
:::

::: check chk:f5-13-which-part
Which part of @eq:f5-13-fisher do you change in each case, and how? (a) A road helps the animals to cross a mountain. (b) Fewer young live through the winter. (c) The ponds are smaller and hold fewer animals.
:::
