---
title: Stability in the phase plane
---

The skin of a bean leaf has pores that open and close. An open pore lets water out. When the leaf has lost too much water, the pores close, but not at once. So the leaf can dry a little too far, recover, hold a little too much water, and open its pores too wide. Then the state goes round its resting point and comes nearer with each round.

On a phase line a fixed point pulls or pushes. In a plane there are more ways, because there are more directions to come from. Before any formula, look at the pictures in @fig:f5-05-stability-gallery.

## Four pictures to know

::: figure fig:f5-05-stability-gallery {fig=f5-05-stability-gallery width=1 alt="Four small phase planes with a circle in the middle. Panel a: paths from all sides bend and run straight into a filled circle. Panel b: two paths wind round a filled circle and come closer with each turn. Panel c: arrows run to an open circle along one slanted line and away from it along another, and other paths come near and turn away. Panel d: paths wind outwards from an open circle."}
Four ways to be near a fixed point. (a) All paths go in: a stable node. (b) The paths go round and in: a stable spiral. (c) In along one line, out along another: a saddle. (d) Round and out: an unstable spiral.
:::

*A node.* In panel (a) the paths come from all sides and go in. The bulb is of this kind.

*A spiral.* In panel (b) they go round and in. Two things are needed for this: each variable acts on the other, and the two actions have opposite signs. The leaf has them. More water opens the pores, and open pores lose water.

*A saddle.* In panel (c) the paths come in along one line and leave along another. On the saddle of a horse a ball rolls to the middle along the back, and off to the sides. A saddle is unstable, since almost every start leaves it. The point $(2, 2)$ of the island is a saddle, and the line of arrival is the critical line.

*Out.* In panel (d) the paths go round and out. Turn the arrows of (a) round and you have an unstable node.

A fixed point in the plane is stable when all starts close to it come to it, from every direction. One direction of escape is enough to spoil it.

## The test of four slopes

Sometimes the eye is not sure. Then use the slopes, as on the phase line. Now two rates depend on two variables, so there are four.

Let $u$ be the gap in $x$ and $v$ the gap in $y$, both small. Each rate is zero at the fixed point. Close to it, each rate is about a straight-line sum of both gaps:
$$ \frac{du}{dt} = a\,u + b\,v, \qquad \frac{dv}{dt} = c\,u + d\,v. $$ {#eq:f5-05-four-slopes}

| Slope | It says how much |
| --- | --- |
| $a$ | the rate of $x$ changes per unit of $x$ |
| $b$ | the rate of $x$ changes per unit of $y$ |
| $c$ | the rate of $y$ changes per unit of $x$ |
| $d$ | the rate of $y$ changes per unit of $y$ |

You find $a$ when you hold $y$ still and take the derivative of $dx/dt$ with respect to $x$. The three others come in the same way. For the bulb the four numbers stand in the equations: $a = -1$, $b = 0.5$, $c = 0.5$ and $d = -1$.

::: proposition prop:f5-05-four-slopes (The test of four slopes) {lean="none: the box below derives the conditions; the full theorem is in Mathematics 3.0, Volume N4, on linear systems and on linearization"}
Let the two rates have continuous slopes near a fixed point, with the values $a$, $b$, $c$, $d$ there.

1. If $a + d < 0$ and $a d - b c > 0$, the fixed point is stable.
2. If $a d - b c < 0$, it is a saddle, so it is unstable.
3. If $a d - b c > 0$ and $a + d > 0$, it is unstable.
4. The paths close to it go round it when $(a - d)^2 + 4 b c < 0$.
:::

::: derivation der:f5-05-straight-paths (Where the test comes from) {lean="none: school algebra, done in full in the text"}
*Step 1. Look for a straight path.* Suppose a path runs straight along $v = m u$, with a fixed steepness $m$. Then @eq:f5-05-four-slopes becomes $\frac{du}{dt} = (a + b m)\,u$ and $\frac{dv}{dt} = (c + d m)\,u$.

*Step 2. Name the pace.* The first equation is $du/dt = s\,u$ with $s = a + b m$. It is the rule of the phase line: the gap goes like $e^{s t}$.

*Step 3. Stay on the line.* Since $v = m u$, also $dv/dt = m\,du/dt = m s\,u$. So $c + d m = m s$, or $m (s - d) = c$.

*Step 4. Get rid of $m$.* Step 2 says $b m = s - a$. Multiply step 3 by $b$ and put this in:
$$ (s - a)(s - d) = b c, \qquad \text{or} \qquad s^2 - (a + d)\,s + (a d - b c) = 0. $$
If $b$ is zero you cannot find $m$ this way, but the last equation still gives the right paces, $a$ and $d$.

*Step 5. Read the two answers.* The two solutions of such a quadratic equation have the sum $a + d$ and the product $a d - b c$. If the product is below zero, one pace is above zero and one is below: in along one line, out along the other. If the product is above zero, both have the sign of the sum. So both gaps shrink exactly when the sum is below zero.

*Step 6. No straight path.* The equation has real solutions only if $(a + d)^2 - 4(a d - b c) \ge 0$. Multiply out, and this is $(a - d)^2 + 4 b c \ge 0$. If it is below zero, there is no straight path at all, and the state goes round. Then the width of the turns goes like $e^{(a + d) t / 2}$, as Volume N4 shows.
:::

So the sum $a + d$ asks whether the two variables calm themselves, and $a d - b c$ asks whether this is stronger than the help that they give to each other. Condition 4 can hold only when $b c$ is below zero, so when the two actions have opposite signs, as in the leaf.

::: example ex:f5-05-test-the-bulb (The bulb and the leaf)
*The bulb.* The sum is $-1 + (-1) = -2$, below zero. The difference is $(-1) \times (-1) - 0.5 \times 0.5 = 0.75$, above zero. So $(6, 4)$ is stable. The spiral condition gives $0 + 4 \times 0.25 = 1$, not below zero. So it is a node.

*The leaf, with made-up numbers.* Let $u$ be the extra water and $v$ the extra opening, with $a = -0.4$, $b = -2$, $c = 2$ and $d = -0.4$ per hour. The sum is $-0.8$. The difference is $0.16 + 4 = 4.16$. The spiral condition gives $4 \times (-2) \times 2 = -16$, below zero. So it is a stable spiral.
:::

::: example ex:f5-05-test-the-island (The island)
In @eq:f5-05-flower the slopes of the first rate are $a = -1$ and $b = 1$, and $d = -1$. For $c$ write the bent part as $\frac{10 x^2}{16 + x^2} = 10 - \frac{160}{16 + x^2}$. Its derivative is $\frac{320\,x}{(16 + x^2)^2}$.

*At $(2, 2)$:* $c = 640/400 = 1.6$, and the difference is $1 - 1.6 = -0.6$. It is a saddle.

*At $(8, 8)$:* $c = 2560/6400 = 0.4$, and the difference is $1 - 0.4 = 0.6$. The sum is $-2$. It is stable.

*At $(0, 0)$:* $c = 0$, and the difference is 1. It is stable: an island with few of both loses both.
:::

## Where the test is silent

The test speaks of starts that are close enough. It does not say how close, and it cannot see the critical line. For that you need the whole picture.

When $a d - b c$ is zero, or when it is above zero and $a + d$ is zero, the test cannot decide. Chapter 9, Two species, begins with the second case. And if the four slopes are guessed, the answer is a guess.

::: check chk:f5-05-four-signs
A fixed point has $a = -0.3$, $b = 1$, $c = -1$ and $d = 0.1$. Is it stable? Do paths go round?
:::
