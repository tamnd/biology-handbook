---
title: Exercises
---

A pocket calculator is enough for all of them. Give units, and test each formula at one limit.

::: exercise exr:f5-06-thick-scent {level=1 kind=computation}
The scent around a yeast cell has \qty{66}{nmol/L}, and $K_\mathrm{d}$ is \qty{22}{nmol/L}. What share of the receptors is full at rest? How many are that of 13,000? How many more would be full with twice the scent?
:::

::: exercise exr:f5-06-half-time {level=1 kind=computation}
A drug-like molecule (made-up numbers) binds with $k_\mathrm{on} = \qty{1.0e6}{L/(mol.s)}$ and leaves with $k_\mathrm{off} = \qty{0.010}{1/s}$.

1. What is $K_\mathrm{d}$?
2. The ligand is at $K_\mathrm{d}$. After what time is half of the gap closed?
3. Now the ligand is washed away. How long does it take until half of the pairs are gone?
:::

::: exercise exr:f5-06-swallowed-pairs {level=1 kind=derivation}
A cell pulls each full receptor inside at the rate $g$. It strips off the ligand and puts the empty receptor back on the skin at once. Draw the boxes and arrows. Write the equation for $C$, and find the new half point.
:::

::: exercise exr:f5-06-which-is-fast {level=1 kind=context}
Name the fast part and the slow part, and say which one follows the other.

1. The number of guests in a café, and the number of people who live in the town.
2. Oxygen on the haemoglobin of a climber's blood, and the amount of haemoglobin that the body has made.
3. The nectar in a flower, and the number of bees on it, when one bee empties a flower in one visit.
:::

::: exercise exr:f5-06-first-bite {level=1 kind=computation}
An enzyme (made-up numbers) has $k_1 = 10$ for each µmol/L and second, $k_{-1} = \qty{100}{1/s}$ and $k_2 = \qty{50}{1/s}$. There is \qty{0.5}{µmol/L} of it, and \qty{5}{µmol/L} of substrate.

1. Compute $K_\mathrm{d}$, $K_\mathrm{M}$ and $V_\mathrm{max}$.
2. Compute the size $\varepsilon$ of the first bite. May you use the shortcut?
3. What is the first rate?
:::

::: exercise exr:f5-06-yeast-balls {level=2 kind=data}
Kate Andrews and co-workers put yeast in small balls of jelly and dropped them into peroxide. A ball sinks and rises again. In peroxide of strength 1.0 (in units of the bottle) the times were 9, 9, 10, 11 and 11 seconds. At strength 0.2 they were 24, 25, 26, 26 and 27 seconds [@andrews2019].

1. Take the medians. By what factor do the strengths differ, and by what factor do the rates differ?
2. Which half point in the curve of Michaelis and Menten fits both medians?
3. The time holds the sinking too. In which direction does this push your answer?
:::

::: exercise exr:f5-06-two-papers {level=2 kind=data}
Raths and co-workers measured $k_\mathrm{on} = \qty{4.9e4}{L/(mol.s)}$ and $k_\mathrm{off} = \qty{1.1e-3}{1/s}$ for alpha-factor [@raths1988]. Yi and co-workers used $k_\mathrm{on} = \qty{2e6}{L/(mol.s)}$ and $k_\mathrm{off} = \qty{1e-2}{1/s}$ in their model [@yi2003].

1. For each pair of numbers compute $K_\mathrm{d}$, the share full at \qty{10}{nmol/L} and the time in which half of the gap closes.
2. Which one measurement would tell best between the two?
:::

::: exercise exr:f5-06-line-of-rates {level=2 kind=data}
In an example with made-up numbers, a ligand is added at four strengths, and the rate of settling is read from each curve.

| Ligand (nmol/L) | 5 | 10 | 20 | 40 |
| --- | ---: | ---: | ---: | ---: |
| Rate (1/s) | 0.00125 | 0.00150 | 0.00200 | 0.00300 |

Find $k_\mathrm{on}$, $k_\mathrm{off}$ and $K_\mathrm{d}$. A fifth point at \qty{400}{nmol/L} gives \qty{0.0060}{1/s}. What does the model expect there, and what do you conclude?
:::

::: exercise exr:f5-06-wrong-guest {level=2 kind=derivation}
A molecule I looks like the substrate. It sits in the same place of the enzyme, and it leaves again unchanged. Such a molecule is a [[competitive-inhibitor>]]. Its binding is fast, with the dissociation constant $K_\mathrm{I}$. The free I is held at the concentration $I$.

1. Write $D$ for the pairs of enzyme and I. Express $D$ by the free enzyme $E$.
2. Now all enzyme is $E_0 = E + C + D$. Go through @der:f5-06-mm again, and find $v$.
3. Which of the two numbers of the curve has changed? What happens when $S$ is far above the half point?
:::

::: exercise exr:f5-06-crowded-flask {level=2 kind=estimation}
In @est:f5-06-ligand-used the cells held one part in 200 of the scent. How many cells must there be in a millilitre before the pairs hold a tenth of the scent, at \qty{22}{nmol/L} and with half of the 13,000 receptors full?
:::

::: exercise exr:f5-06-fly-border {level=2 kind=computation}
In the egg of a fruit fly, Bicoid falls along the egg as $\mathrm{e}^{-s/\lambda}$, where $s$ is the distance from the head end and $\lambda$ is about \qty{100}{µm}. A gene answers with a Hill function of exponent 5 [@gregor2007]. The egg is about \qty{500}{µm} long.

1. By what factor does Bicoid fall between the place with 90 percent of the answer and the place with 10 percent?
2. How far apart are the two places? What share of the egg is that?
3. How far apart would they be with the exponent 1?
:::

::: exercise exr:f5-06-twenty-sites {level=2 kind=context}
A newspaper writes: "The motor of the bacterium has a Hill exponent of 20. This shows that exactly 20 signal molecules bind to it at the same moment." Judge both parts of the second sentence. What may one conclude from the exponent?
:::

::: exercise exr:f5-06-time-of-a-run {level=3 kind=derivation}
Start from @eq:f5-06-reduced. Bring all $S$ to one side and integrate from the start to the time $t$.

1. Show that $K_\mathrm{M} \ln(S_0/S) + (S_0 - S) = V_\mathrm{max}\,t$.
2. For the flask of this chapter, $K_\mathrm{M} = 30$, $V_\mathrm{max} = 2$ and $S_0 = 30$. When is half of the substrate used? When are nine tenths used?
3. What does the equation become when $S_0$ is much smaller than $K_\mathrm{M}$? And when it is much larger?
:::

::: exercise exr:f5-06-round-corner {level=3 kind=derivation}
The curve of the leaf turns at one RuBP for each site. How round is that corner? Let the total RuBP be equal to the sites, $S_\mathrm{T} = E_0$, and let $y$ be the share of full sites.

1. Show that $K_\mathrm{M}\,y = E_0\,(1 - y)^2$.
2. Compute $y$ for the leaf, with \qty{4}{mmol/L} of sites and a $K_\mathrm{M}$ of \qty{0.02}{mmol/L}.
3. Show that $y$ is about $1 - \sqrt{K_\mathrm{M}/E_0}$ when $K_\mathrm{M}$ is much smaller than $E_0$.
:::

::: exercise exr:f5-06-tired-enzyme {level=3 kind=context}
In strong peroxide the catalase of yeast slowly loses its activity. Plan a version of the lab that can tell two things apart: a curve that bends because the enzyme is full, and one that bends because the enzyme is being harmed. Say what you vary, what you hold fixed, what your control is, and which result would speak for which reason. Use no peroxide above 3 percent.
:::
