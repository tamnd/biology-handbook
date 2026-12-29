---
title: How fast binding settles
---

A new partner lands near the yeast cell. How long does it take until its cups have the news? A signal that comes an hour late is of little use to a cell that divides every few hours.

## Look at the gap

Go back to the table of the last section, where the level at rest was 500. Write down how much is still missing at each minute.

| Minute | Full | Gap to 500 | Gap divided by the gap before |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 500 | |
| 1 | 66 | 434 | 0.868 |
| 2 | 123 | 377 | 0.868 |
| 3 | 173 | 327 | 0.868 |
| 4 | 216 | 284 | 0.868 |

In each minute the gap loses the same share, 0.132 of itself, and that is $0.066 + 0.066$. A gap that shrinks like this is an [[exponential-decay]].

::: derivation der:f5-06-gap (The gap shrinks at one fixed rate) {lean="none: a linear equation of the first order; Math 3.0, Volume N4, has the theorem"}
Multiply out @eq:f5-06-binding and collect the two terms with $C$:
$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_\mathrm{on} L R_\mathrm{T} - (k_\mathrm{on} L + k_\mathrm{off})\,C. $$
Write $r = k_\mathrm{on} L + k_\mathrm{off}$ for the bracket, and take it out in front:
$$ \frac{\mathrm{d}C}{\mathrm{d}t} = r\,\Big(\frac{k_\mathrm{on} L R_\mathrm{T}}{r} - C\Big) = r\,(C_\mathrm{rest} - C). $$
The fraction is the level at rest: divide its top and bottom by $k_\mathrm{on}$ and you get @eq:f5-06-level. Now let $u = C_\mathrm{rest} - C$ be the gap. The level $C_\mathrm{rest}$ does not change, so $u$ changes by the opposite of $C$:
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = -r\,u, \qquad\text{so}\qquad u(t) = u(0)\,\mathrm{e}^{-r t}. $$
Put $u$ back. With no pairs at the start, $u(0) = C_\mathrm{rest}$, and
$$ C(t) = C_\mathrm{rest}\,(1 - \mathrm{e}^{-r t}), \qquad r = k_\mathrm{on} L + k_\mathrm{off}. $$ {#eq:f5-06-settle}
:::

::: remark rem:f5-06-recall-exp (The calculus that you need here)
The function $\mathrm{e}^{-rt}$ has the slope $-r$ times its own value. After the time $\ln 2/r = 0.693/r$ it has fallen to one half, after twice that time to one quarter. The equation $\mathrm{d}u/\mathrm{d}t = -ru$ has no other solutions than its multiples: Math 3.0, Volume N4, has the theorem.
:::

Test the result. At $t = 0$ the exponential is 1, and $C$ is zero. With no ligand $r = k_\mathrm{off}$, and full cups become empty at the rate of leaving.

## The surprise: both rates add

The rate of settling is the *sum* of binding and leaving. Many people expect the difference. But the gap closes from both sides. While the pairs grow, fewer cups are free to take new ligand, and more full ones lose theirs. Both effects bring the level nearer.

So more ligand lifts the level and shortens the wait.

| Ligand (nmol/L) | $L/K_\mathrm{d}$ | Share full at rest | Rate $r$ (1/s) | Half of the gap closes in |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0.0011 | 10.5 min |
| 2.24 | 0.1 | 0.09 | 0.0012 | 9.5 min |
| 22.4 | 1 | 0.50 | 0.0022 | 5.3 min |
| 224 | 10 | 0.91 | 0.0121 | 1.0 min |

This answers the first question of the chapter opening: with ten times the scent the cups settle about five times sooner. @fig:f5-06-settling (a) shows three of these cases.

::: figure fig:f5-06-settling {fig=f5-06-settling width=1 alt="a: share of full receptors against time, 0 to 40 minutes. Three curves go flat at 0.09, 0.50 and 0.91. An open circle marks half of each level, at 9.5, 5.3 and 1.0 minutes. b: the rate of settling against the ligand, a straight line from 1.1 to 6.0 thousandths per second at 100 nanomoles in a litre."}
The clock of binding, computed with the rates of alpha-factor. (a) More ligand gives a higher level and a shorter wait. Open circles mark half of each level. (b) The line starts at $k_\mathrm{off}$, and its slope is $k_\mathrm{on}$.
:::

Panel (b) shows how such rates are measured. Nobody can watch binding by itself, because leaving starts at once. But the rate of settling can be read from a curve, at several concentrations of ligand. The line through the values gives leaving at its foot and binding in its slope.

## When the clock would tell you that you are wrong

The gap must shrink at one rate. If the measured curve has a fast part and then a slow part, there are two kinds of cup, or a step after binding. And the line in panel (b) must stay straight. If it goes flat at high ligand, something else sets the pace, for example a slow change of shape in the protein.

The model also leaves things out. Ligand comes to the cell by [[diffusion>]], and in still water that can be the slow part. And a living cell takes its receptors in and makes new ones.

::: check chk:f5-06-why-sum
A friend says: "Leaving works against binding. So the more often ligands leave, the longer it takes until the balance is there." What is wrong with that?
:::

::: check chk:f5-06-wash
Cells with half of their cups full are moved into clean water. Which rate sets the pace now, and how long does it take until one quarter of the cups is full?
:::
