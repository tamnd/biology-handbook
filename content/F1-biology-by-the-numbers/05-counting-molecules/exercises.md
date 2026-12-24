---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every count, carry the volume and the concentration with it, and say in which cell the count holds. Give each value with its unit, and keep answers to a factor of two.

::: exercise exr:f1-05-cross-bridge {level=1 kind=computation}
Cross the counting bridge of @sec:the-counting-bridge.

1. A pinch of salt is about \qty{0.1}{g}. Common salt has a molar mass of about \qty{58.5}{g/mol}. How many formula units is that?
2. A sample holds \qty{3e20}{} molecules of glucose, molar mass about \qty{180}{g/mol}. What mass is that, in grams?
:::

::: exercise exr:f1-05-nanomolar-counts {level=2 kind=computation}
Use the nanomolar rule: in an *E. coli* of \qty{1}{fL}, one nanomolar is about one molecule. Give the rough count for each concentration in such a cell.

1. A protein at \qty{10}{nM}.
2. A protein at \qty{1}{\micro M}.
3. A small molecule at \qty{1}{mM}.
:::

::: exercise exr:f1-05-recall-volumes {level=1 kind=context}
From memory, give the volume of an *E. coli*, a budding yeast cell, and a human cell, each with its unit and to a factor of two. Then say why \qty{1}{\micro m^3} and \qty{1}{fL} are the same volume.
:::

::: exercise exr:f1-05-human-cell {level=2 kind=computation}
A human cell is about \qty{2000}{fL}, not \qty{1}{fL}. Use $N = c \, V \, N_\mathrm{A}$ (@eq:f1-05-count).

1. About how many copies of a protein at \qty{1}{nM} are in a human cell?
2. About how many at \qty{1}{\micro M}?
3. In one sentence, say why the same concentration gives so many more copies in a human cell than in a bacterium.
:::

::: exercise exr:f1-05-count-to-conc {level=2 kind=computation}
Turn a count back into a concentration in an *E. coli* of \qty{1}{fL}, using @eq:f1-05-conc.

1. A protein is present at 10 copies. What concentration is that, in nanomolar?
2. A gene sits on one copy of the chromosome, so one copy per cell. What concentration is that?
3. Why is there no concentration in that cell between zero and about one nanomolar?
:::

::: exercise exr:f1-05-chance {level=2 kind=estimation}
A protein is made and broken at random, so its count per cell follows the pattern of @rem:f1-05-poisson: the fraction of cells with no copy is about $e^{-\bar{N}}$, and the relative spread is about $1/\sqrt{\bar{N}}$.

1. At an average of \qty{0.5}{} copies per cell, about what fraction of cells hold none?
2. At an average of \qty{2}{} copies, about what fraction hold none?
3. At an average of \qty{100}{} copies and at \qty{1e4}{} copies, give the relative spread. Which count looks steady from cell to cell?
:::

::: exercise exr:f1-05-water {level=2 kind=estimation}
Water in a cell sits at about \qty{40}{M}.

1. Estimate the number of water molecules in a human cell of about \qty{2000}{fL}.
2. Give the answer as a power of ten, and say why it is good only to about a factor of two.
:::

::: exercise exr:f1-05-dilution-report {level=3 kind=data}
Carry out @lab:f1-05-dilution and report your work.

1. Give the cup at which you could no longer see the colour, and note the control cup of plain water.
2. Taking a strong food colour as about \qty{1}{mM} and a drop as \qty{0.05}{mL}, estimate the count of dye molecules in a drop of the first cup you called clear.
3. In one sentence, say what the activity shows about reading a count from what the eye can see.
:::

::: exercise exr:f1-05-fermi-body {level=3 kind=estimation}
Estimate the total number of copies of one transcription factor in all the cells of your body, if it sits at about \qty{1}{nM} in each cell. You will need the copies in one human cell and the number of cells in a body, about \qty{3e13}{} from Chapter 4. Where a factor is unsure, guess it with a low and a high limit and take their [[geometric-mean|geometric mean]]. Give your working as a chain of powers of ten, and give the answer as an order of magnitude. This is a [[fermi-estimate|Fermi estimate]] of the kind you met in Chapter 3.
:::
