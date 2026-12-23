---
title: Buffer capacity and the useful range
---

A buffer is not a bottomless store. It holds the pH only until one partner runs out, as @sec:how-the-pair-holds-the-line showed. Two questions follow. How much acid or base can a given buffer take before it fails? And over what range of pH does a buffer work well at all? The answers decide which buffer you pick for a job.

The first question is about the size of the store. We measure it as buffer capacity.

::: definition def:f2-15-buffer-capacity (Buffer capacity) {lean="none: a term of chemistry, not a statement of mathematics"}
The **buffer capacity** of a solution is the amount of strong acid or strong base it can take up for a given change in [[ph>]]. A buffer of high capacity takes a large addition with only a small change in pH. Capacity grows with the total amount of the two partners, and it is largest when the two are present in equal amounts.
:::

Two things set the capacity. The first is plain: the more of each partner the buffer holds, the more acid or base it can take. A buffer made at $\qty{1}{mol/L}$ in each partner takes ten times the addition of one made at $\qty{0.1}{mol/L}$, for the same change in pH. Double the concentrations and you double the store on both sides.

The second is the ratio of the two partners, and it is less obvious. The capacity is largest when the base and the acid are equal, at $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$. There each partner is plentiful, so the buffer resists a push in either direction equally well. Move away from the pKa and one partner grows scarce. A buffer at two steps above its pKa, with the base a hundred times the acid, has almost no acid left to take up an added base. It is nearly spent on one side before you start. @fig:f2-15-buffer-capacity draws the capacity against pH.

::: figure fig:f2-15-buffer-capacity {fig=f2-15-buffer-capacity width=0.85 alt="A graph with pH along the bottom and buffer capacity up the side. A single hump rises to a peak and falls away on both sides. The peak sits above the point marked pKa on the horizontal axis. A shaded band one pH step wide on each side of the peak, from pKa minus one to pKa plus one, is marked the useful range. Outside the band the curve is low, marked one partner too scarce. The curve is schematic."}
Buffer capacity against pH, for a buffer of one conjugate pair. The capacity peaks where the pH equals the pKa of the acid, because there the two partners are equal and both plentiful. It falls away on each side as one partner grows scarce. The shaded band, from one step below the pKa to one step above, is the useful range: within it the buffer still holds a fair reserve of both partners. The curve is schematic, drawn to show the shape.
:::

This gives a simple working rule, the useful range of a buffer.

::: principle prin:f2-15-useful-range (A buffer works within one step of its pKa) {scope="a buffer of a single weak acid and its conjugate base"}
A buffer holds the pH well only within about one pH step of the pKa of its weak acid, from $\mathrm{p}K_\mathrm{a} - 1$ to $\mathrm{p}K_\mathrm{a} + 1$. Across this range the ratio of base to acid runs from 1 to 10 to 10 to 1, so both partners stay plentiful. Outside it one partner is below a tenth of the other, the capacity on that side is small, and the buffer soon fails. To hold a chosen pH, pick a weak acid whose pKa is close to that pH.
:::

So the pKa is the first thing you look at when you choose a buffer. To hold a solution near pH 7, you do not pick acetic acid, whose pKa is 4.76. At pH 7, more than two steps above its pKa, almost no acetic acid is left. You pick an acid with a pKa near 7, such as the dihydrogenphosphate ion, whose pKa is 7.2 [@flowers2019]. Work the choice through.

::: example ex:f2-15-choose-buffer (Choosing a buffer for pH 7.4)
You need a buffer to hold a cell culture at pH 7.4. Of the acids below, which makes the best buffer at that pH, and in what ratio of base to acid?

- acetic acid, $\mathrm{p}K_\mathrm{a} = 4.76$;
- the dihydrogenphosphate ion, $\mathrm{p}K_\mathrm{a} = 7.2$;
- the ammonium ion, $\mathrm{p}K_\mathrm{a} = 9.25$.

The target pH 7.4 must fall within one step of the pKa. Acetic acid, at 4.76, is far too acidic; ammonium, at 9.25, is too basic. The dihydrogenphosphate ion, at 7.2, is only 0.2 steps away, so it is the right choice. Find the ratio from @eq:f2-15-hh:
$$ 7.4 = 7.2 + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}, \qquad \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = 0.2, \qquad \frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = 10^{0.2} \approx 1.6. $$
So you mix the base, hydrogenphosphate, with the acid, dihydrogenphosphate, in a ratio of about 1.6 to 1. The ratio is close to 1, so the buffer sits near its peak capacity, which is what you want.
:::

::: check chk:f2-15-capacity-peak
At what pH is the capacity of a buffer largest, in terms of the pKa of its acid? Why is the capacity largest there?
:::

::: check chk:f2-15-double-conc
You make a second batch of the same buffer, but with twice the concentration of each partner. How does its capacity compare with the first batch, and does its pH change?
:::

::: check chk:f2-15-pick-acid
You must hold a solution at pH 9.0. From the three acids of @ex:f2-15-choose-buffer, which do you pick, and why?
:::
