---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-08-three-readings {level=1 kind=computation}
The blank gives 1,200 on the display (made-up numbers). Three samples give 300, 120 and 1.2.

1. Calculate the share and the absorbance of each.
2. Which reading would you not trust, and what do you do next?
:::

::: exercise exr:f7-08-weak-jars {level=1 kind=estimation}
Each jar of a row lets 0.9 of the red light through. Guess first, and calculate then.

1. After how many jars has less than half of the light come through?
2. Which share comes through ten jars? Many people answer "nothing". Which mistake is behind this answer?
:::

::: exercise exr:f7-08-long-bacterium {level=1 kind=estimation}
In @est:f7-08-one-bacterium the inside of a cell held \qty{1.7}{\micro mol/L} of EGFP, with a coefficient of 55,900 litres per mole and centimetre.

1. How long must a cuvette be that is filled with this liquid, so that the absorbance is 0.1?
2. How many cells of \qty{1}{\micro m} must stand one behind the other for this?
:::

::: exercise exr:f7-08-three-tubes {level=1 kind=context}
Three tubes stand in a dark room: GFP in water, blue dye in water, and yeast in water. A blue lamp shines on them from the left, and you look from the front.

1. Predict what you see in each tube.
2. You put on glasses that stop blue and let green through. What do you see now?
:::

::: exercise exr:f7-08-three-samples {level=1 kind=data}
Three samples with made-up readings:

| Sample | 260 nm | 280 nm | 320 nm |
| --- | --- | --- | --- |
| A | 0.90 | 0.48 | 0.00 |
| B | 0.30 | 0.50 | 0.01 |
| C | 0.50 | 0.40 | 0.25 |

1. Calculate the ratio for each.
2. Which one is mostly protein, and which one is cloudy?
3. May you call A pure DNA?
:::

::: exercise exr:f7-08-new-protein {level=2 kind=computation}
A made-up protein of \qty{20000}{g/mol} has 2 tryptophans, 5 tyrosines and 1 disulfide bond.

1. Calculate its $\varepsilon$ at 280 nm.
2. A pure solution shows 0.65 in a cuvette of \qty{1}{cm}. What is its concentration in micromoles per litre and in grams per litre?
3. In a changed form one tryptophan is exchanged for phenylalanine. Somebody uses the old coefficient for it. By which factor is the result wrong, and in which direction?
:::

::: exercise exr:f7-08-hidden-protein {level=2 kind=derivation}
Take the coefficients of @ex:f7-08-ratio, and let $p$ be the share of protein in the mass.

1. Write the ratio as a function of $p$.
2. Up to which share of protein does the ratio stay at 1.8 or above?
3. What do you say to a colleague who writes "ratio 1.8, so the DNA is pure"?
:::

::: exercise exr:f7-08-the-ceiling {level=2 kind=derivation}
In an instrument the stray light is the share $s$ of the light of the blank.

1. Show that no sample can show an absorbance above $-\log_{10}\bigl(s/(1+s)\bigr)$.
2. Calculate this ceiling for $s = 0.002$.
3. With $s = 0.001$, what does the display show for a true absorbance of 2?
:::

::: exercise exr:f7-08-glow-and-amount {level=2 kind=derivation}
The light of fluorescence is proportional to the share of the light that the sample absorbs, $1 - 10^{-A}$.

1. For small $A$ this share is close to $2.303\,A$. Compare the two at $A = 0.05$.
2. You double the amount and go from $A = 1$ to $A = 2$. By what factor does the light rise?
3. Which rule for a measurement follows from this?
:::

::: exercise exr:f7-08-bent-numbers {level=2 kind=derivation}
A phone stores for each amount of light $I$ the number $I^g$, with one fixed $g$, for example 0.45.

1. Show that the phone's absorbance is $g$ times the true one.
2. Show that an unknown cup, read from the line of the same photograph, still gets the right number of spoons.
3. What goes wrong if $g$ is not the same for dark and for bright places?
:::

::: exercise exr:f7-08-bead-line {level=2 kind=data}
Tubes with a known number of beads (in units of $10^8$ in each millilitre, made-up numbers) show these optical densities:

| Beads | 0.8 | 1.6 | 3.2 | 6.4 | 12.8 |
| --- | --- | --- | --- | --- | --- |
| Optical density | 0.10 | 0.20 | 0.40 | 0.80 | 1.30 |

1. Up to where is the line straight?
2. A culture shows 0.50. How many beads would give the same reading?
3. Another culture shows 1.30, and diluted to a quarter it shows 0.45. What do you report, and why not 12.8?
:::

::: exercise exr:f7-08-two-losses {level=2 kind=data}
A cell with GFP is filmed for 30 minutes, with one picture each minute. Its light falls from 1,000 to 512. A second cell is lit only at the start and at the end, and falls from 1,000 to 950 (made-up numbers).

1. Which share would be left if bleaching were the only cause?
2. What share does each of the 30 pictures take?
3. The film is to show how fast the protein is broken down. What do you change, and which cell is the control?
:::

::: exercise exr:f7-08-slow-green {level=3 kind=context}
Cells with X joined to GFP give less green light at one temperature than at another. There may be less protein. Or the protein is there, and its group is formed more slowly. Write a plan for an experiment that separates the two. Say what each explanation predicts, which controls you need, what you count as a replicate, and who does not know the names of the samples.
:::

::: exercise exr:f7-08-fit-the-mixtures {level=3 kind=data}
These are the mixtures of @ev:f7-08-nine-mixtures [@thermo2021].

| Protein, percent of the mass | 0 | 42.9 | 60 | 71.4 | 83.3 | 90 | 92.9 | 95.2 | 98.4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ratio 260/280 | 1.94 | 1.89 | 1.84 | 1.74 | 1.60 | 1.45 | 1.34 | 1.21 | 0.89 |

1. Take 20 for DNA at 260 nm, and $20/1.94$ at 280 nm. Find with a program the two coefficients of the protein that fit the points best.
2. Which ratio does your fit give for the protein by itself?
3. Compare the fitted value at 280 nm with the 1.00 of the usual protein. What does the difference say about albumin?
:::

::: exercise exr:f7-08-judge-a-figure {level=3 kind=context}
Find an article that is free to read, with a chart of green light from cells. Answer the four questions of @sec:light-in-the-lab-across-scales in one sentence each. Then look for the missing control in the methods and in the supplement. Write one polite question to the authors that a single extra measurement could answer.
:::
