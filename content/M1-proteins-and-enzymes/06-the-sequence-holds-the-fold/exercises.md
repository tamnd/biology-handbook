---
title: Exercises
---

Use \qty{5.7}{kJ/mol} for one factor of ten at \qty{25}{°C}, and $R = \const{R}$. The free energy $\Delta G$ is always that of the step from folded to open.

::: exercise exr:m1-06-what-breaks {level=1 kind=context}
Say for each treatment whether it breaks peptide bonds, disulfide bonds or only weak contacts of a protein.

1. Ten minutes in boiling water.
2. An hour with the enzymes of the stomach and the gut.
3. A concentrated solution of urea.
4. A small thiol in large excess, together with urea.
:::

::: exercise exr:m1-06-ten-cysteines {level=1 kind=computation}
A protein has ten cysteines and five native bridges. In how many ways can the ten pair up? What percentage of the chains is right by luck?
:::

::: exercise exr:m1-06-copies-in-a-cell {level=1 kind=computation}
A protein has $\Delta G = \qty{22.8}{kJ/mol}$ at \qty{25}{°C}. A cell holds 50,000 copies of it. About how many are open at any moment?
:::

::: exercise exr:m1-06-seven-links {level=1 kind=context}
Seven neighbours in a strand of a protein are Val, Lys, Leu, Glu, Ile, Ser, Phe. In a strand the side chains point to one face and the other in turn. What will the two faces be like, and which one lies on the core?
:::

::: exercise exr:m1-06-read-a-curve {level=1 kind=data}
Made-up data for the melting of a small protein:

| Temperature in °C | 40 | 44 | 48 | 52 | 56 | 60 |
| --- | --- | --- | --- | --- | --- | --- |
| Open chains in % | 2 | 8 | 31 | 69 | 91 | 98 |

1. Estimate the melting temperature.
2. What does a tube at \qty{44}{°C} hold, if the protein melts as one unit?
3. The animal it comes from has a body heat of 37 degrees. Is that a safe distance?
:::

::: exercise exr:m1-06-six-ribonucleases {level=2 kind=data}
Pace and co-workers measured the free energy of opening of six small ribonucleases at pH 7 and \qty{25}{°C} [@pace1998b]. One kilocalorie is \qty{4.184}{kJ}.

| Ribonuclease | $\Delta G$ in kcal/mol |
| --- | --- |
| Sa2 | 2.9 |
| Sa3 | 5.6 |
| Sa | 6.1 |
| T1 | 6.6 |
| Ba | 8.7 |
| A | 9.2 |

1. Change the smallest and the largest value into kilojoules per mole.
2. About which share of the chains is open for each of these two?
3. All six proteins do nearly the same work. What does the table say about the sentence "a protein is as firm as its work requires"?
:::

::: exercise exr:m1-06-hole-in-the-core {level=2 kind=computation}
Take a simple model of the holes in T4 lysozyme. The smallest hole, 24 cubic ångströms, costs \qty{11}{kJ/mol}, and the largest, 150 cubic ångströms, costs \qty{21}{kJ/mol}. In between the loss grows on a straight line.

1. What does a hole of 80 cubic ångströms cost?
2. What would the change of the side chain cost if the neighbours moved up and left no hole at all?
3. Where might this last amount come from?
:::

::: exercise exr:m1-06-fever-and-margin {level=2 kind=computation}
A made-up enzyme melts at \qty{45}{°C} with $\Delta H = \qty{400}{kJ/mol}$.

1. Calculate $\Delta S$, and then $\Delta G$ and the open share at \qty{37}{°C}.
2. Do the same at \qty{40}{°C}.
3. The cell takes open chains apart. What happens to the amount of the enzyme during a fever, although its gene is read as always?
:::

::: exercise exr:m1-06-longest-blind-chain {level=2 kind=estimation}
Each joint of a chain has 3 positions, and the chain tries $10^{13}$ shapes in a second.

1. How long does it take a piece of 10 joints to try all its shapes?
2. How many joints may a chain have so that a blind search ends within a second?
3. What does this say about helices and turns, which are often about ten links long?
:::

::: exercise exr:m1-06-thinner-egg {level=2 kind=context}
You claim that egg white sets because the open chains meet each other. Plan an experiment with egg white and water that could prove you wrong. Name what you change, what you keep the same, what you measure, how many times you do it, and the result that would speak against you.
:::

::: exercise exr:m1-06-lemon-table {level=2 kind=data}
Here are made-up readings from @lab:m1-06-egg-white, on the scale from 0 to 4.

| Added | Cold | Hot | Cooled |
| --- | --- | --- | --- |
| water | 1, 1, 0, 1, 1 | 3, 3, 4, 3, 3 | 3, 3, 4, 3, 3 |
| salt | 0, 1, 0, 0, 1 | 4, 4, 4, 3, 4 | 4, 4, 4, 3, 4 |
| lemon | 2, 3, 2, 2, 3 | 3, 2, 4, 3, 3 | 3, 2, 4, 3, 3 |

1. Give the middle value and the range of each group.
2. Which statements do the readings support? (a) Lemon juice clouds the white in the cold. (b) Salt clouds the white in the cold. (c) After heating, salt makes more cloud than water. (d) The effect of heat does not go back within half an hour.
3. Do they show that the chains in the cold lemon jars are open?
:::

::: exercise exr:m1-06-slope {level=3 kind=derivation}
Let $f = K/(1+K)$ be the open share, with $K = e^{-\Delta G/(RT)}$ and $\Delta G = \Delta H\,(1 - T/T_\text{half})$, where $T_\text{half}$ is the melting temperature.

1. Show that the slope of $f$ against $T$ at the melting temperature is $\Delta H/(4RT_\text{half}^2)$.
2. Calculate it for ribonuclease A, with \qty{476}{kJ/mol} and \qty{335.2}{K}, in percent for each degree.
3. A straight line with this slope would go from 0 to 100 percent in how many degrees?
:::

::: exercise exr:m1-06-seed {level=3 kind=context}
Before 1969 a critic could say: "In your tube a small part of the chain never opened. It served as a seed, and the seed got its shape in the cow." Plan two different tests of this idea that do not need a chain made by hand. For each, name the control and the result that would speak for the critic.
:::

::: exercise exr:m1-06-ten-degrees {level=3 kind=data}
Klink and co-workers measured the activity of their proteins at \qty{10}{°C} and not at 25 or 37. Use the data for the protein without the bridge from 26 to 84: middle at \qty{26.8}{°C}, $\Delta H = \qty{294}{kJ/mol}$.

1. Calculate the open share at 10 and at \qty{25}{°C}.
2. Suppose that they had measured at \qty{25}{°C} and found two thirds of the activity of ribonuclease A. Which wrong conclusion would lie near?
3. Why is it not enough to correct the value afterwards by the open share?
:::

::: exercise exr:m1-06-shuffled-sequence {level=3 kind=context}
You write the 124 letters of ribonuclease on cards, shuffle them, and have the gene for the new order made. The new protein has the same number of oily, polar and charged side chains as before.

1. Do you expect one definite shape, a loose chain or a clump? Give reasons.
2. A second gene keeps the *pattern* of oily and polar links but exchanges the oily ones among each other at random. What do you expect now?
3. Which single measurement would you make first with each protein, and what would you use as a control?
:::
