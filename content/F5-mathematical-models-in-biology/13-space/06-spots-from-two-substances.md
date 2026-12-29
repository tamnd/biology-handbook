---
title: Spots from two substances
---

Now to the fish. How can mixing ever make a pattern? With one substance on an even ground it cannot. A hill loses and a hollow gains, and that is the end of the hill. Turing's idea in 1952 was to take *two* substances that change each other [@turing1952].

## One cell with an activator and an inhibitor

Think of a cell in the skin of a fish. It makes two substances.

- The *activator* makes more of itself, and it also makes more of the second substance.
- The *inhibitor* takes the activator away, and it fades by itself as well.

At some level of both, making and losing are in balance. Let $u$ be how far the activator stands above this level, and $w$ the same for the inhibitor. Take these made-up rules, with an hour as the unit of time:

<!-- bhb:allow U003 the numbers in the rules are rates in units of one per hour -->
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2w, \qquad \frac{\mathrm{d}w}{\mathrm{d}t} = 2u - 3w. $$ {#eq:f5-13-one-cell}

Push the activator up a little, $u = 1$ and $w = 0$, and follow the rules in steps of 0.1 hours. The first step gives $u = 1 + 0.1 \times 1 = 1.1$ and $w = 0 + 0.1 \times 2 = 0.2$.

| Time in hours | 0 | 0.1 | 0.2 | 0.3 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Activator $u$ | 1 | 1.10 | 1.17 | 1.22 | 1.12 | 0.66 | 0.15 |
| Inhibitor $w$ | 0 | 0.20 | 0.36 | 0.49 | 0.78 | 0.54 | 0.13 |

The activator rises at first. Then the inhibitor catches up and pulls it down, and both go back to rest. This state is stable, in the sense of Chapter 5, Phase lines and planes.

## Two cells and a wall with holes

Put two such cells side by side. The left one starts above rest, $u = 1$, and the right one the same amount below, $u = -1$. They stay mirror images, so we follow the left one.

In the wall between them there are holes. The left cell stands at $u$ and the right cell at $-u$, so the *difference* is $2u$. If the holes let a share $m$ of the difference through per hour, the left cell loses $2mu$ per hour.

*First try: holes for both*, with $m = 0.5$ for each substance. Then the left cell also loses $u$ of the activator and $w$ of the inhibitor per hour.

*Second try: holes that let only the inhibitor through*, with $m = 1$:

$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2w, \qquad \frac{\mathrm{d}w}{\mathrm{d}t} = (2u - 3w) - 2w. $$

What do you expect? Here is the activator in the left cell, by hand for the first steps and then by a computer.

| Time in hours | 0 | 0.1 | 0.2 | 0.3 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Holes for both | 1 | 1.00 | 0.96 | 0.90 | 0.38 | 0.07 | 0.00 |
| Holes for the inhibitor | 1 | 1.10 | 1.17 | 1.22 | 1.48 | 1.87 | 2.98 |

Look at the last row. The inhibitor did what mixing always does and became more even. And the difference in the activator *grew*. The left cell went up and the right cell went down.

## Why the leak makes it worse

Follow the story of @fig:f5-13-two-cells once round.

::: mechanism mech:f5-13-pattern-from-mixing (How a leak can make a difference grow)
1. *Chance.* By chance the left cell has a little more activator than the right one.
2. *Make.* The activator makes more of itself, and it makes inhibitor. So the left cell also has more inhibitor.
3. *Leak.* The inhibitor leaks through the wall. On the left there is now less than the left cell needs to hold its activator down. On the right there is more than the right cell can bear.
4. *Grow.* On the left the activator rises, on the right it falls. The difference is larger than before, and the story starts again.

::: figure fig:f5-13-two-cells {fig=f5-13-two-cells width=1 alt="Four panels, each with two cells and in each cell two bars, one for the activator and one for the inhibitor. Panel a, chance: the left activator is a little higher. Panel b, make: the left cell has more of both. Panel c, leak: an arrow carries the inhibitor to the right, and its bars become nearly equal. Panel d, grow: the left activator is high and the right one low."}
One turn of the wheel. Only the inhibitor passes through the wall. The dashed line is the level at rest. A drawing with made-up heights.
:::
:::

When does this happen? Use the trick of Chapter 6, Binding and enzymes: at the border between growing and dying the changes are slow, so set the rate of the inhibitor to zero.

::: derivation der:f5-13-when-a-difference-grows (When does the difference grow?) {lean="none: a worked case of two linear rules with chosen numbers; the numbers are checked on the page"}
Only the inhibitor gets through, with a share $m$ per hour. In the left cell it loses $3w$ by fading and $2mw$ through the wall. It is at rest when
$$ 2u = (3 + 2m) \, w, \qquad \text{so} \qquad w = \frac{2u}{3 + 2m}. $$
Put this into the rule for the activator:
<!-- bhb:allow U003 the numbers in the rules are rates in units of one per hour -->
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2 \times \frac{2u}{3 + 2m} = \left( 1 - \frac{4}{3 + 2m} \right) u. $$
The bracket decides. Without holes, $m = 0$, it is $1 - 4/3 = -0.33$, and the difference dies. At $m = 0.5$ it is $1 - 4/4 = 0$. At $m = 1$ it is $1 - 4/5 = 0.2$, and the difference grows.
:::

The exact sum, without the trick, gives the same border and a growth of 0.24 per hour for $m = 1$. And if the activator leaks as well, by the same share? Then the bracket is $1 - 2m - 4/(3 + 2m)$, which starts at $-0.33$ and only falls.

::: definition def:f5-13-diffusion-driven (Diffusion-driven instability) {lean="none: a name in words; the two boxes of the text show it with numbers"}
A state at rest has a **diffusion-driven instability** when it is stable as long as everything is well mixed, and becomes unstable because the substances spread at different speeds.
:::

So the second question of this chapter has a careful answer. Mixing by itself makes no spots. Two substances that push each other, *and* that mix at different speeds, can. And the cells must feed the reaction all the time. Cut off the supply, and mixing wins.

## Why the pattern has a width

A skin has more than two cells. Take a long line of them and let the activator spread too, with the diffusion coefficient $D_u$, and the inhibitor with $D_w$. Which differences grow now?

In *narrow* stripes even the slow activator evens out. In a *wide* stripe the inhibitor has nowhere to go, so each piece is again a single cell that goes back to rest. Between the two lies a width that grows fastest.

Take a wave of stripes with the length $L$ from one stripe to the next. Mixing makes it fade at the rate $(2\pi/L)^2$ times the diffusion coefficient, because each derivative of a wave brings down a factor $2\pi/L$. The table has the bracket of the derivation for $D_u = 1$ and $D_w = 20$, in squares of the width of a cell per hour.

| Length $L$ in cells | 5 | 7 | 10 | 14 | 20 | 40 |
| --- | --- | --- | --- | --- | --- | --- |
| Growth of the difference per hour | -0.70 | -0.01 | 0.24 | 0.23 | 0.10 | -0.17 |

Stripes about ten cells apart win, and those five or forty cells apart fade away. The width comes from the reactions and the two diffusion coefficients. A body twice as long gets twice as many stripes, and *not* stripes of twice the width. Now look again at the angelfish.

In this example a pattern appears only when $D_w$ is more than 9 times $D_u$ (one of the exercises finds this number). For other reactions the border lies elsewhere, but the inhibitor must be the faster one: help near by, hindrance far away. Alfred Gierer and Hans Meinhardt came to the same rule in 1972 [@gierer1972].

@fig:f5-13-patterns shows a whole skin of 60 by 60 cells in the computer.

::: figure fig:f5-13-patterns {fig=f5-13-patterns width=1 alt="Three square maps of the activator, dark where there is more. Panel a, inhibitor 5 times faster: no pattern. Panel b, 20 times faster: winding stripes about ten cells apart. Panel c, the same with one more term: dark spots, most of them round, at about even distances."}
Three runs of a small program with the rules of this section, from tiny differences by chance. One more term stops the growth when the difference is large. (a) $D_w/D_u = 5$. (b) $D_w/D_u = 20$. (c) As (b), but the activator helps itself a little more above rest than below. All numbers are made up.
:::

Chemistry has such a pattern in a dish. In 1990 the group of Patrick De Kepper in Bordeaux saw spots stand still in a gel that was fed with fresh chemicals from both sides [@castets1990]. In animals the question is harder.

::: check chk:f5-13-both-the-same
Someone says: "I shake the two cells so well that both substances are the same on both sides." What becomes of the pattern?
:::

::: check chk:f5-13-cut-the-fish
Suppose that the skin of a fish follows @fig:f5-13-patterns (b), with stripes 2 millimetres apart. The fish is 10 millimetres long, then 20. About how many stripes does it have each time?
:::
