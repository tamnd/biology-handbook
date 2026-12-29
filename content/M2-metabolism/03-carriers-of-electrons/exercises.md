---
title: Exercises
---

One star is a short problem, two stars take a page, and three stars bring several ideas together.

::: exercise exr:m2-03-whole-fat {level=1 kind=computation}
Tripalmitin, a fat with three chains of palmitic acid on a glycerol, is $\mathrm{C_{51}H_{98}O_6}$.

1. How many electrons does one molecule give?
2. How many oxygen molecules does it take?
3. What ratio of carbon dioxide to oxygen would a meter show?
:::

::: exercise exr:m2-03-volts-to-kilojoules {level=1 kind=computation}
Use @fig:m2-03-ladder.

1. How many kilojoules per mole does a pair of electrons set free on its way from NADH to pyruvate, under standard conditions?
2. How many from lactate to oxygen?
3. Add the two. Which fall from the text do you get, and why?
:::

::: exercise exr:m2-03-lemon-juice {level=1 kind=computation}
Lemon juice has a pH near 2.

1. What is the potential of the pair of hydrogen ions and hydrogen at pH 2, with hydrogen at a pressure of one bar?
2. What is the potential of oxygen and water at pH 2?
3. How large is the distance between them?
:::

::: exercise exr:m2-03-candle-in-room {level=2 kind=estimation}
A closed room is 4 metres long, 3 metres wide and 2.5 metres high. Air is 21 percent oxygen. A mole of gas fills about 24 litres at room temperature.

1. How many moles of oxygen are in the room?
2. In how many hours would the candle of @est:m2-03-candle-person use one twentieth of it? (Do this on paper only.)
3. What percentage of the air is carbon dioxide after that time? Compare it with the 0.04 percent of fresh air.
:::

::: exercise exr:m2-03-second-drop {level=2 kind=derivation}
Show from @eq:m2-03-in-the-cell that two pairs with two electrons each are at the same potential in the cell exactly when

$$ \frac{RT}{2F} \ln \frac{r_1}{r_2} = E'^{\circ}_2 - E'^{\circ}_1, $$

where $r_1$ and $r_2$ are the ratios of empty to full. Then find, at 25 °C, the ratio of $\mathrm{NAD^+}$ to NADH that brings NAD level with a pair at $-0.19$ volts whose two forms are equal in amount.
:::

::: exercise exr:m2-03-read-the-meter {level=2 kind=data}
An example with made-up numbers. A meter measures the breath of a mouse in a chamber every six hours.

| Time | Oxygen in, mmol | Carbon dioxide out, mmol |
| --- | --- | --- |
| 18:00 to 24:00, it eats | 24.0 | 23.0 |
| 0:00 to 6:00, it eats | 22.0 | 20.9 |
| 6:00 to 12:00, food taken away | 14.0 | 11.2 |
| 12:00 to 18:00, no food | 12.0 | 8.6 |

1. Work out the ratio for each row.
2. How does the fuel change over the day?
3. How many moles of electrons went to oxygen in 24 hours?
4. Ratios of protein lie near 0.8. Why can you not say from the third row which mixture was burned?
:::

::: exercise exr:m2-03-bacterial-pools {level=2 kind=computation}
Use the table for *Escherichia coli* in @sec:two-pools-for-two-jobs.

1. Work out the potentials of NAD and of NADP at 25 °C from the total amounts.
2. How many kilojoules per mole lie between the two pools?
3. The numbers are totals. Suppose that nine tenths of the NADH is bound to protein, and none of the $\mathrm{NAD^+}$. How does the potential of free NAD change?
:::

::: exercise exr:m2-03-missing-tube {level=2 kind=context}
A report on a new plant says: "We ground the leaves, added methylene blue and malate, and kept out the air. The blue faded in ten minutes. So the plant has an enzyme that oxidises malate."

1. List the controls that are missing, and say what each of them would rule out.
2. Which step of Thunberg's method is missing, and why does it matter for this claim?
:::

::: exercise exr:m2-03-why-not-nad {level=2 kind=estimation}
Suppose an enzyme passed the hydrogens of succinate to $\mathrm{NAD^+}$ and not to FAD.

1. What would $\Delta G'^{\circ}$ be, in kilojoules per mole?
2. In the mitochondria take 8 for the ratio of $\mathrm{NAD^+}$ to NADH. How large must the ratio of succinate to fumarate be for the step to go, at 25 °C?
3. Compare your answer with what a cell can hold: tens of millimoles per litre at most, and hardly less than a few molecules.
:::

::: exercise exr:m2-03-design-a-gauge {level=3 kind=context}
You want to know the ratio of free $\mathrm{NADP^+}$ to free NADPH in the liquid of a yeast cell. Design the measurement after the model of @ev:m2-03-williamson.

1. What must the enzyme be like that you choose as a gauge? Give four conditions.
2. Which substances do you measure, and how do you stop the cell?
3. How do you test the assumption of equilibrium?
4. Which result would make you give up the method?
:::

::: exercise exr:m2-03-grip-of-a-pocket {level=3 kind=derivation}
A flavin has the potential $E'^{\circ}_\mathrm{free}$ in water. A protein binds the empty form with the dissociation constant $K_\mathrm{e}$ and the full form with $K_\mathrm{f}$.

1. Draw a square with free and bound flavin, empty and full, at its corners. Use the fact that free energy does not depend on the path to show that $E'^{\circ}_\mathrm{bound} = E'^{\circ}_\mathrm{free} + (RT/2F) \ln (K_\mathrm{e}/K_\mathrm{f})$.
2. Test the result with the numbers of @ex:m2-03-grip-to-volts.
3. The highest and the lowest potential of a flavin in an enzyme are $+0.15$ and $-0.47$ volts. Which ratios of the two constants belong to them? Take $-0.21$ volts for the free flavin.
:::

::: exercise exr:m2-03-two-claims {level=3 kind=context}
Judge these two claims with what you know from the chapter. Say what is right, what is wrong, and which measurement would decide.

1. "A bird that flies over high mountains, where oxygen is thin, gets more from fat than from sugar, because fat gives more energy for each gram."
2. "A cell with a low ratio of $\mathrm{NAD^+}$ to NADH has more energy than a cell with a high one."
:::

::: exercise exr:m2-03-dye-ladder {level=3 kind=data}
An example with made-up numbers. Three dyes are tested in tubes without air, with the same washed muscle and \qty{20}{mmol/L} succinate. Each dye is at \qty{0.05}{mmol/L} and takes two electrons.

| Dye | $E'^{\circ}$ in volts | Share that is colourless at the end |
| --- | --- | --- |
| A | $+0.05$ | more than 0.99 |
| B | $-0.05$ | 0.58 |
| C | $-0.15$ | 0.02 |

1. For dye B work out the equilibrium constant at 25 °C from the potentials, and the share that you expect. (The fumarate in the tube comes from the dye only.)
2. Do the same for dye C. Does the table agree?
3. How could you use such a set of dyes to find the potential of an unknown pair?
:::
