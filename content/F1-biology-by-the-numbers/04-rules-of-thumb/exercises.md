---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every number, ask the three questions of a benchmark: which organism, in which condition, and from which source? Give each value with its unit.

::: exercise exr:f1-04-name-parts {level=1 kind=context}
A benchmark has four parts: a value, an organism, a condition, and a source. For each number below, give all four parts. Invent a plausible source if you must, but mark it as a guess.

1. A ribosome is \qty{20}{nm} across.
2. *E. coli* doubles in \qty{20}{min}.
3. A cell is about 70 percent water.
:::

::: exercise exr:f1-04-catch-claims {level=1 kind=context}
For each claim, say whether it is sound or absurd, name the benchmark you set beside it, and give the rough factor by which a wrong claim is off.

1. "One *E. coli* holds about three thousand proteins."
2. "A human body holds about thirty trillion cells."
3. "A protein molecule has a mass of about one gram."
:::

::: exercise exr:f1-04-which-group {level=1 kind=context}
The twenty benchmarks fall into four groups: sizes and masses; what a cell is made of; energy and rates; and time, body and planet. Put each of these in its group: the resting power of a person, the diameter of a ribosome, the water fraction of a cell, the speed of translation, the carbon in all life.
:::

::: exercise exr:f1-04-nanomolar {level=2 kind=computation}
Use the nanomolar rule: one nanomolar is about one molecule in the volume of an *E. coli*, \qty{1}{\micro m^3}.

1. A protein is held at \qty{100}{nM} in an *E. coli*. About how many copies is that?
2. A signalling molecule is held at \qty{1}{\micro M}. About how many copies in the same cell?
3. One copy of a protein in an *E. coli* is about what concentration, in nanomolar?
:::

::: exercise exr:f1-04-proteins-body {level=2 kind=estimation}
Estimate the number of protein molecules in a whole human body from two benchmarks: about \qty{1e10}{} proteins in one cell, and about \qty{3e13}{} cells in a body.

1. Multiply the two benchmarks to get the number of proteins in the body.
2. Give your answer as a single power of ten, and say why it is good to no better than a factor of ten.
:::

::: exercise exr:f1-04-ribosome-fraction {level=2 kind=computation}
A fast-growing *E. coli* holds about \qty{7e4}{} ribosomes, each about \qty{20}{nm} across. Take a ribosome as a ball of diameter \qty{20}{nm}, so radius \qty{10}{nm}.

1. Find the volume of one ribosome, in cubic micrometres. Use $V = \frac{4}{3}\pi r^3$.
2. Find the total volume of all the ribosomes.
3. The cell is about \qty{1}{\micro m^3}. What fraction of the cell is ribosomes? Does the answer seem possible?
:::

::: exercise exr:f1-04-kt-temperature {level=2 kind=computation}
The thermal energy $kT$ is about \qty{2.5}{kJ/mol} at \qty{25}{°C}, which is \qty{298}{K}. It grows in proportion to the absolute temperature.

1. What is $kT$ at the \qty{37}{°C} of your body, which is \qty{310}{K}?
2. By what percent does it change from \qty{25}{°C} to \qty{37}{°C}?
3. Does this change spoil the benchmark \qty{2.5}{kJ/mol} for use across the range of life? Say why.
:::

::: exercise exr:f1-04-doubling {level=2 kind=estimation}
An *E. coli* doubles every \qty{20}{min} in rich food at \qty{37}{°C}.

1. Starting from one cell, how many cells are there after eight hours of such growth, if nothing limits them?
2. Give the answer as a power of ten. Why does real growth stop long before this number in a small flask?
:::

::: exercise exr:f1-04-carbon-share {level=2 kind=computation}
All life on Earth holds about \qty{550}{Gt} of carbon [@baron2018]. All humans together hold about \qty{0.06}{Gt} of carbon.

1. What fraction of the living carbon of the planet is human?
2. Plants hold about \qty{450}{Gt}. What fraction of all living carbon is in plants?
3. In one sentence, say what these fractions tell you about where the mass of life sits.
:::

::: exercise exr:f1-04-measure-apple {level=3 kind=data}
Carry out @lab:f1-04-count-cells and report your work.

1. Give the mass and the worked volume of each of your three fruits, and the cell count you reached for each.
2. State your result as an honest range, from the smallest count to the largest, with a middle value.
3. Compare your middle value with the benchmark of \qty{3e13}{} human cells in a body. Within what factor do they agree? Name one thing that could have made your count too large or too small.
:::

::: exercise exr:f1-04-build-card {level=3 kind=estimation}
Build your own card of five benchmarks for a part of biology you care about, for example the brain, the blood, or a crop plant.

1. For each of the five, give the value, the organism, the condition, and a source you have checked.
2. Pick one of the five and estimate it yourself, independently, from other benchmarks. Say whether your estimate lands within a factor of ten of the published value.
3. Say which of your five was hardest to find a source for, and why a number with no source is not yet a benchmark.
:::

::: exercise exr:f1-04-fermi-ribosomes {level=3 kind=estimation}
Estimate the total number of ribosomes in your whole body. You will need the ribosomes in one cell and the cells in a body, both from @sec:the-twenty-to-know or from an estimate of your own. Where a factor is unsure, guess it with a low and a high limit and take their geometric mean. Give your working as a chain of powers of ten, and give the answer as an order of magnitude, not an exact number. This is a [[fermi-estimate>]], the back-of-the-envelope reckoning you meet in the next chapter.
:::
