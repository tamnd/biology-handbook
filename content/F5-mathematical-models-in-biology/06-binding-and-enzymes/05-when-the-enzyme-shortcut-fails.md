---
title: When the enzyme shortcut fails
---

Hold a green leaf against the light. Its cells are full of chloroplasts, and the chloroplasts are full of one enzyme. Rubisco puts carbon dioxide on a sugar with five carbon atoms, called RuBP for short. In the juice of a chloroplast there are 2 to \qty{5}{mmol/L} of its active sites [@lawlor2002; @caemmerer2020]. So the enzyme is about as plentiful as the sugar that it works on. Our shortcut was made for a flask with a trace of enzyme. Does it hold in a leaf? You need a test.

## What does the enzyme bite off?

The shortcut keeps $S$ still while the enzyme fills. So the filling must take little out of the store.

::: derivation der:f5-06-condition (The size of the first bite) {lean="none: an estimate of sizes that gives a condition, not a theorem with an error bound"}
At its level, the enzyme holds $C = E_0 S_0/(K_\mathrm{M} + S_0)$ of the substrate. Divide by the whole store $S_0$. The share of the store that sits in pairs is
$$ \varepsilon = \frac{C}{S_0} = \frac{E_0}{K_\mathrm{M} + S_0}. $$ {#eq:f5-06-epsilon}

*Now the clocks.* The gap closes at the rate $k_1 S_0 + k_{-1} + k_2$, which is $k_1 (S_0 + K_\mathrm{M})$. So the fast time is $t_\mathrm{fast} = 1/\big(k_1(S_0 + K_\mathrm{M})\big)$. The slow time is the store divided by the first rate: $t_\mathrm{slow} = S_0/v = (K_\mathrm{M} + S_0)/(k_2 E_0)$. Divide the fast one by the slow one:
$$ \frac{t_\mathrm{fast}}{t_\mathrm{slow}} = \frac{k_2 E_0}{k_1 (K_\mathrm{M} + S_0)^2} = \frac{k_2/k_1}{K_\mathrm{M} + S_0} \times \varepsilon. $$

*Compare.* We know that $k_2/k_1$ is at most $K_\mathrm{M}$. So the first factor is below 1, and the clocks differ by even more than the bite says.
:::

If $\varepsilon$ is much smaller than 1, the first bite is small, the clocks are far apart, and the shortcut holds. Lee Segel and Marshall Slemrod gave this condition its mathematical form in 1989 [@segel1989]. Even with little substrate the shortcut works when $E_0$ is small against $K_\mathrm{M}$.

Try the two flasks of @fig:f5-06-phase-path, both with 30 of substrate and a $K_\mathrm{M}$ of 30.

| | Little enzyme | Much enzyme |
| --- | ---: | ---: |
| $E_0$ (µmol/L) | 0.2 | 30 |
| $\varepsilon = E_0/(30 + 30)$ | 0.003 | 0.5 |
| Time of the look | 10 s | 0.1 s |
| Product, full model (µmol/L) | 9.10 | 9.5 |
| Product, shortcut (µmol/L) | 9.12 | 13.0 |

In the first flask the shortcut is wrong by 2 parts in 1,000, in the second by more than a third. The shortcut believes that all 30 of substrate are free in the water. In truth about a third of them sit in the enzyme for most of that time.

## The leaf

Now rubisco. Its $K_\mathrm{M}$ for free RuBP is about \qty{0.02}{mmol/L} [@lawlor2002]. Take \qty{4}{mmol/L} of sites, and as much as \qty{8}{mmol/L} of RuBP. Then $\varepsilon = 4/(0.02 + 8) = 0.50$. That is not small. The formula of Michaelis and Menten must not be used with the *total* RuBP. It still holds for the *free* RuBP. But free is not what a chemist measures in a crushed leaf.

::: derivation der:f5-06-half-of-total (Where are half of the sites full?) {lean="none: two lines of algebra at one point of the curve"}
At the half point the free RuBP equals $K_\mathrm{M}$. The bound RuBP is one half of the sites, $E_0/2$. The total $S_\mathrm{T}$ is the sum:
$$ S_\mathrm{T} = K_\mathrm{M} + \frac{E_0}{2}. $$ {#eq:f5-06-half-total}
:::

With the numbers of the leaf that is $0.02 + 4/2 = 2.02$, in mmol/L. The simple formula would put the half point at 0.02, a hundred times too low. The curve has another shape as well (@fig:f5-06-leaf). Each new RuBP finds a free site at once, so the line goes straight up until the sites are full. Then it turns sharply, at about one RuBP for each site.

::: figure fig:f5-06-leaf {fig=f5-06-leaf width=1 alt="Left: a leaf cell with green chloroplasts, one enlarged with many round sites, nearly each with a dot in it. Right: share of sites filled against total RuBP for each site, 0 to 5. A solid line rises straight, turns near 1 and goes flat. A dashed line is near 1 from the start. Marks: below 2, slower; 4 to 5, normal plants."}
Rubisco in its chloroplast. Left: a drawing, not to scale. Right: the computed share of full sites. Solid: with the bound RuBP counted. Dashed: the simple formula, used wrongly with the total. The marks are from tobacco plants [@price1995].
:::

::: evidence ev:f5-06-tobacco (Does a leaf follow the free sugar or the total?)
*Question.* How far can the RuBP of a leaf fall before the leaf takes up less carbon dioxide?

*Method.* G. Dean Price and co-workers bred tobacco plants with less of one enzyme that helps to make RuBP again. In each plant they measured the RuBP and the uptake of carbon dioxide [@price1995].

*Control.* Sister plants from the same seed with the normal activity.

*Result.* Normal leaves had 4 to 5 molecules of RuBP for each site of rubisco. The uptake fell only when RuBP was down to 30 to 40 percent of normal, below 2 for each site.

*Rules out.* The simple formula with the total RuBP. It would keep nine tenths of the speed down to \qty{0.18}{mmol/L} of sugar.

*Open.* Our model turns at 1 for each site, and the plants began to slow below 2. A review puts the turn at 1 to 1.5 [@lawlor2002]. In part of the chloroplasts there may be less light, and other molecules sit on some sites. The figures do not tell which reason counts.
:::

## How often does this happen?

Kathy Albe and co-workers compared 140 pairs of a molecule and the sites of its enzyme in several organisms. In 88 percent of them the molecule was at least as plentiful as the sites [@albe1990]. So the shortcut often holds in cells, but not everywhere. When it fails, take the total, free plus bound, as the slow variable, as we did for the leaf.

::: check chk:f5-06-epsilon-by-hand
An enzyme has \qty{1}{µmol/L} of sites and a $K_\mathrm{M}$ of \qty{50}{µmol/L}. There is only \qty{0.5}{µmol/L} of substrate, less than enzyme. May you use the shortcut?
:::
