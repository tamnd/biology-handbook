---
title: An enzyme curve from two clocks
---

In a cell of baker's yeast sits an enzyme with the name catalase. It takes hydrogen peroxide apart into water and oxygen. One of its active sites can break up about 278,000 molecules in a second [@switala2002]. That is its best. At \qty{94}{mmol/L} it works at half of this speed. Where does such a curve come from, with a half point and a top speed?

## First by hand

Take the made-up enzyme of the last section. The level of the pairs looks like the level of binding, with another constant: $(50 + 10)/2 = 30$, in µmol/L. Each busy enzyme makes 10 products in a second, and there is \qty{0.2}{µmol/L} of enzyme.

| Substrate (µmol/L) | Share busy | Pairs (µmol/L) | Rate, 10 times the pairs (µmol/L in 1 s) |
| ---: | ---: | ---: | ---: |
| 10 | $10/(30 + 10) = 0.25$ | 0.05 | 0.5 |
| 30 | $30/(30 + 30) = 0.50$ | 0.10 | 1.0 |
| 90 | $90/(30 + 90) = 0.75$ | 0.15 | 1.5 |
| 300 | $300/(30 + 300) = 0.91$ | 0.18 | 1.8 |

Three times the substrate, from 10 to 30, doubles the rate. From 30 to 90 it gives only half as much again.

## Then with letters

::: derivation der:f5-06-mm (From two clocks to one curve) {lean="none: algebra from the quasi-steady state; the error of the approximation is the open part"}
*The fast part is at its level.* Flow in equals flow out:
$$ k_1 E S = (k_{-1} + k_2)\,C. $$

*Free enzyme is all enzyme minus the pairs.* Put $E = E_0 - C$, divide by $k_1$, and give the fraction a name:
$$ (E_0 - C)\,S = K_\mathrm{M}\,C, \qquad K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1}. $$

*Collect $C$.* Multiply out, and bring $C S$ to the right:
$$ E_0 S = K_\mathrm{M} C + S\,C = (K_\mathrm{M} + S)\,C, \qquad\text{so}\qquad C = \frac{E_0 S}{K_\mathrm{M} + S}. $$

*The slow step makes the product.* The rate is $v = k_2 C$. It is largest when all enzyme is busy, and that top speed is $V_\mathrm{max} = k_2 E_0$. So
$$ v = \frac{V_\mathrm{max}\,S}{K_\mathrm{M} + S}. $$ {#eq:f5-06-mm}
:::

This is the [[michaelis-menten-equation>]], and $K_\mathrm{M}$ is the [[michaelis-constant>]]. Volume M1 has the enzyme and the experiment of 1913, when the first step was taken to be in balance. The quasi-steady state asks for less. George Briggs and J. B. S. Haldane used it in 1925 [@briggs1925]. Here the equation is an example of a method: *find the fast part, put it at its level, and keep one slow equation*.

Check the units: 1/s divided by L/(mol s) makes $K_\mathrm{M}$ a concentration. Check the limits. For small $S$ the bottom is nearly $K_\mathrm{M}$, so $v \approx (V_\mathrm{max}/K_\mathrm{M})\,S$: twice the substrate, twice the rate. For large $S$ the rate is nearly $V_\mathrm{max}$ and does not depend on $S$. At $S = K_\mathrm{M}$ it is one half of the top.

::: example ex:f5-06-catalase-weak (Catalase in thin peroxide)
How fast does one site of yeast catalase work at \qty{10}{mmol/L} of peroxide? The share of the top speed is $10/(94 + 10) = 0.096$. So the site breaks up $278000 \times 0.096 = 26688$ molecules in a second, about 27,000. In strong peroxide do not trust the formula: there such an enzyme soon loses its activity [@switala2002], and that is not in the equation.
:::

## One equation for the whole run

The curve also gives the whole run, because the store shrinks by what the enzyme takes:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\frac{V_\mathrm{max}\,S}{K_\mathrm{M} + S}. $$ {#eq:f5-06-reduced}

A pocket calculator can walk along it in steps of five seconds. From 30 the rate is 1.00, so after 5 seconds 25.0 is left. There the rate is $2 \times 25/(30 + 25) = 0.91$, and after 10 seconds 20.5 is left. The full model, with steps of half a thousandth of a second, has 25.1 and 20.8. That is the profit of the shortcut: you leave out the fast clock and may take long steps.

## What the curve does not know

The model had three rate constants, and the curve has two numbers. Many enzymes with different $k_1$, $k_{-1}$ and $k_2$ give the same curve. From the curve you cannot get the three back. The information went away together with the fast clock. Chapter 14, Fitting, meets this trap again.

In particular, $K_\mathrm{M}$ is not the strength of binding. Split the fraction, and it is $k_{-1}/k_1 + k_2/k_1 = K_\mathrm{d} + k_2/k_1$. So $K_\mathrm{M}$ is never below $K_\mathrm{d}$. The two are nearly equal only when $k_2$ is small against $k_{-1}$, that is, when most pairs fall apart before they react. For our enzyme $K_\mathrm{d} = 50/2 = 25$, and $K_\mathrm{M} = 30$.

::: check chk:f5-06-same-curve
Compare @eq:f5-06-level and @eq:f5-06-mm. Which letters play the same part? What is new in the second one?
:::

::: check chk:f5-06-double-enzyme
You put twice as much enzyme into the flask. What happens to $V_\mathrm{max}$, and what happens to $K_\mathrm{M}$?
:::
