---
title: Exercises
---

Before you compute, draw the picture that you expect. "The seabirds" are @eq:f5-05-allee with $r = 0.2$ per year, $A = 50$ and $K = 400$ pairs. Numbers without a source are made up.

::: exercise exr:f5-05-smaller-pond {level=1 kind=computation}
A smaller pond has $r = 0.3$ per month and $K = 600$ snails, with the logistic rule of @eq:f5-05-pond.

1. Compute the change at 150, 300 and 700 snails.
2. Draw the phase line with all circles and arrows.
:::

::: exercise exr:f5-05-read-a-line {level=1 kind=context}
A phase line has a filled circle at 10, an open circle at 40 and a filled circle at 100.

1. Where do starts at 5, 39, 41 and 200 end?
2. Sketch the four stories as graphs against time. Which two stay close for longest?
:::

::: exercise exr:f5-05-three-rules {level=1 kind=computation}
Find all fixed points of each rule, and use the slope to say which are stable.

1. $\frac{dx}{dt} = 6 - 0.3\,x$
2. $\frac{dx}{dt} = x^2 - 9x$
3. $\frac{dx}{dt} = x\,(5 - x)(x - 2)$
:::

::: exercise exr:f5-05-name-the-picture {level=1 kind=computation}
Four fixed points have these slopes $(a, b, c, d)$. Use the test of four slopes and name the picture of @fig:f5-05-stability-gallery that fits.

1. $(-2, 1, 1, -2)$
2. $(1, 0, 0, -1)$
3. $(0.2, -1, 1, 0.2)$
4. $(-1, -3, 1, -1)$
:::

::: exercise exr:f5-05-snail-harvest {level=2 kind=derivation}
Someone takes $h$ snails a month from the first pond, with $r = 0.5$ and $K = 800$. The rule is $\frac{dN}{dt} = 0.5\,N(1 - N/800) - h$.

1. Find the fixed points for $h = 75$, and say which one is stable.
2. What happens for $h = 100$, and what for $h = 110$?
3. The pond with $h = 75$ has 190 snails. What follows, and which idea of this chapter is that?
:::

::: exercise exr:f5-05-two-cliffs {level=2 kind=estimation}
You can bring 90 pairs of the seabirds to two empty cliffs, both with the rule of the seabirds.

1. Compute the change per year for 90, 60, 45 and 30 pairs.
2. Compare three plans: 90 and 0, 60 and 30, 45 and 45.
3. Name one fact that you would find out before you bring a single bird.
:::

::: exercise exr:f5-05-luck-of-the-moths {level=2 kind=data}
Look at the column of Wisconsin in the table of moths. A friend says: "It is luck only. Each moth fails with the same chance $q$, and a colony fails when all its moths fail." So a colony of $n$ moths fails with the chance $q^n$.

1. Find $q$ from the first line, with $n = 2$ and the share 0.21.
2. What does the friend's rule give for 8 moths? Compare with the table.
3. Name two reasons why the rule and the table can differ.
:::

::: exercise exr:f5-05-moss-and-water {level=2 kind=derivation}
Moss on a roof drinks the water in its cushion. Let $x$ be the water and $y$ the moss, with $\frac{dx}{dt} = 10 - x - 2y$ and $\frac{dy}{dt} = 0.5\,x - y$.

1. Say each term in words.
2. Follow the four steps of @mech:f5-05-nullclines and find the fixed point.
3. Is it stable? Do paths go round it?
:::

::: exercise exr:f5-05-poorer-flowers {level=2 kind=derivation}
In @eq:f5-05-flower the number 10 says how many hundred bees the best island can raise each year. The flowers get poorer, and the number falls to 8, and then to 7.

1. Find the fixed points for 8 and for 7.
2. What happens to an island that rests at the upper point, when the flowers get poorer step by step?
3. The flowers recover to 10. Does the island recover?
:::

::: exercise exr:f5-05-who-recovers-first {level=2 kind=data}
Here are three days of two mixed cultures after the sudden change [@sanchezgore2013], read from the drawing as in @fig:f5-05-yeast-plane.

| Day | Culture 5: density | Culture 5: makers | Culture 6: density | Culture 6: makers |
| --- | --- | --- | --- | --- |
| 1 | 11,400 | 0.089 | 15,520 | 0.098 |
| 2 | 4,430 | 0.143 | 12,710 | 0.132 |
| 3 | 4,070 | 0.234 | 13,560 | 0.172 |

1. Compute the density of makers and of takers for each day.
2. Which kind of cell grows again first?
3. Culture 5 died on day 10 of the drawing. How can the makers rise on day 3 and the culture still die?
:::

::: exercise exr:f5-05-ducks-that-return {level=2 kind=context}
A report says: "The number of ducks on the lake fell, rose past its old level, fell and settled again. The ducks follow $\frac{dN}{dt} = f(N)$ with a stable fixed point."

1. Which statement of this chapter does the report break?
2. Give two repairs of the model, and for each one say what you would measure.
:::

::: exercise exr:f5-05-slow-return {level=3 kind=derivation}
Go on with the pond of @exr:f5-05-snail-harvest.

1. Show that the upper fixed point is $N^* = 400 + \sqrt{160000 - 1600\,h}$.
2. Find the slope there for $h = 0$, 75 and 99, and the time scale of the return.
3. A warden may take 10 snails out once and watch the return. What can the warden learn from the time, and what can the warden not learn?
:::

::: exercise exr:f5-05-how-much-help {level=3 kind=derivation}
Give the bulb a general help $h > 0$ on both sides: $\frac{dx}{dt} = 4 + h\,y - x$ and $\frac{dy}{dt} = 1 + h\,x - y$.

1. For which $h$ is the fixed point stable? Can paths go round it?
2. Find the fixed point as a formula in $h$. Check it for $h = 0.5$.
3. What happens to the plant as $h$ comes near to 1? What is missing in the model?
:::

::: exercise exr:f5-05-turns-of-the-leaf {level=3 kind=computation}
Take the made-up leaf, with $a = -0.4$, $b = -2$, $c = 2$ and $d = -0.4$ per hour.

1. Write the quadratic equation for $s$ and show that it has no real solution.
2. One turn takes 3.14 hours. By which factor does the width of the turns fall in one turn?
3. After how many full turns is a gap below 1 percent of its start?
:::

::: exercise exr:f5-05-find-the-distance {level=3 kind=context}
You want to know how far the resting point of a mixed yeast culture lies from the critical line. You may dilute a culture once by a factor that you choose, and then go on as before.

1. Plan the cultures, the factors, the counts and the control.
2. Which result would show that the picture of a critical line is wrong?
3. Which push does this plan never test?
:::
