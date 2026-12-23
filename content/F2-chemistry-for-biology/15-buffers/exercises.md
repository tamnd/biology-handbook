---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each buffer, ask two things: what is the pKa of its weak acid, and what is the ratio of base to acid? The Henderson-Hasselbalch equation, $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}([\mathrm{A^-}]/[\mathrm{HA}])$, turns those two into a pH. Keep in mind that the pH follows the logarithm of the ratio, so a tenfold change in the ratio moves the pH by one step.

::: exercise exr:f2-15-true-false {level=1 kind=context}
For each statement about a buffer, say whether it is true or false, and correct the false ones in a few words.

1. A buffer holds the pH at 7.
2. A buffer resists a change in pH when you add a little acid or base.
3. A buffer can take any amount of acid without its pH falling.
4. A buffer is made of a weak acid and its conjugate base.
:::

::: exercise exr:f2-15-conjugate {level=1 kind=computation}
Each of these is a weak acid. Write its conjugate base, and say which of the two takes up an added hydrogen ion.

1. carbonic acid, $\mathrm{H_2CO_3}$
2. the dihydrogenphosphate ion, $\mathrm{H_2PO_4^-}$
3. the ammonium ion, $\mathrm{NH_4^+}$
:::

::: exercise exr:f2-15-hh-compute {level=2 kind=computation}
Use $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}([\mathrm{A^-}]/[\mathrm{HA}])$ for each buffer.

1. Acetic acid, $\mathrm{p}K_\mathrm{a} = 4.76$, with the base and the acid in equal amounts. Find the pH.
2. Acetic acid, $\mathrm{p}K_\mathrm{a} = 4.76$, with $[\mathrm{A^-}] = \qty{0.20}{mol/L}$ and $[\mathrm{HA}] = \qty{0.020}{mol/L}$. Find the pH.
3. The ammonium ion, $\mathrm{p}K_\mathrm{a} = 9.25$, with $[\mathrm{A^-}] = \qty{0.010}{mol/L}$ and $[\mathrm{HA}] = \qty{0.10}{mol/L}$. Find the pH.
:::

::: exercise exr:f2-15-make-ratio {level=2 kind=computation}
You have acetic acid, $\mathrm{p}K_\mathrm{a} = 4.76$, and its salt. Find the ratio of base to acid, $[\mathrm{A^-}]/[\mathrm{HA}]$, that holds each pH.

1. pH 5.00.
2. pH 4.00.
3. Which of the two buffers holds more acid than base?
:::

::: exercise exr:f2-15-capacity {level=2 kind=context}
A buffer uses a weak acid of $\mathrm{p}K_\mathrm{a} = 7.2$.

1. At what pH is its capacity largest, and what is the ratio of the two partners there?
2. Over what range of pH does the buffer work well?
3. You make a second batch at twice the concentration of each partner. How do its pH and its capacity compare with the first?
:::

::: exercise exr:f2-15-choose {level=2 kind=context}
You must hold three solutions, one at pH 4.7, one at pH 7.2 and one at pH 9.3. You have three weak acids: acetic acid (pKa 4.76), the dihydrogenphosphate ion (pKa 7.2) and the ammonium ion (pKa 9.25).

1. Match each solution to the best weak acid.
2. For each, say roughly what ratio of base to acid you would use.
3. Why would acetic acid be a poor choice to hold pH 7.2?
:::

::: exercise exr:f2-15-blood {level=2 kind=computation}
Use the bicarbonate buffer of blood, $\mathrm{pH} = 6.1 + \log_{10}([\mathrm{HCO_3^-}]/[\mathrm{CO_2}])$.

1. Healthy blood has $[\mathrm{HCO_3^-}] = \qty{24}{mmol/L}$ and $[\mathrm{CO_2}] = \qty{1.2}{mmol/L}$. Find the pH.
2. A person holds their breath, so the carbon dioxide doubles to $[\mathrm{CO_2}] = \qty{2.4}{mmol/L}$, while the hydrogencarbonate stays at $\qty{24}{mmol/L}$. Find the new pH.
3. By how much did the pH fall, and why is the fall equal to $\log_{10} 2$?
:::

::: exercise exr:f2-15-breathing {level=2 kind=context}
Use the bicarbonate pair $\mathrm{CO_2} + \mathrm{H_2O} \rightleftharpoons \mathrm{H^+} + \mathrm{HCO_3^-}$ for a person's blood.

1. The person breathes fast and hard with no exercise. Which partner falls, and does the pH rise or fall?
2. The person then breathes slowly. Which partner builds up, and does the pH rise or fall?
3. Explain why the lungs give a fast control of the blood pH, while the kidneys give a slow one.
:::

::: exercise exr:f2-15-dilute {level=3 kind=estimation}
A buffer holds acetic acid and acetate, each at $\qty{0.10}{mol/L}$, at pH 4.76. You add an equal volume of pure water, halving both concentrations to $\qty{0.050}{mol/L}$.

1. Find the new ratio of base to acid, and the new pH.
2. Explain why the pH barely changes when you dilute a buffer.
3. What does the dilution change, if not the pH?
:::

::: exercise exr:f2-15-kitchen {level=3 kind=estimation}
Design a safe home test, building on @lab:f2-15-kitchen-buffer, to find whether a stronger buffer, with more baking soda, takes more drops of lemon juice before it gives way.

1. Say what you would change between the two glasses, and what you would keep the same.
2. Give a fair control, and say what it shows.
3. Predict, using buffer capacity, which glass takes more drops, and why.
:::
