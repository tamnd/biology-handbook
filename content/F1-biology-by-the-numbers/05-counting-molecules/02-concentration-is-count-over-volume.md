---
title: Concentration is a count over a volume
---

A [[concentration>]] is not a count of molecules. It is a count of molecules shared over a volume: so many for each litre. Two cups of squash at the same concentration taste the same, yet a large cup holds more sugar molecules than a small one, because it holds more of the same drink. The concentration fixes how crowded the molecules are, and the volume fixes how many there are. To reach a count, you need both.

Write this as a short relation. A concentration $c$ is an amount of substance, in moles, divided by the volume it sits in. An amount of substance is a count of molecules divided by Avogadro's number, from the bridge of @sec:the-counting-bridge. Put the two together, and the count of molecules in a volume $V$ at a concentration $c$ is
$$ N = c \, V \, \const{N_A}. $$ {#eq:f1-05-count}
This one line is the whole machinery of the chapter. To find how many molecules are present, multiply the concentration by the volume and by Avogadro's number. To go the other way, divide: a count $N$ in a volume $V$ is a concentration
$$ c = \frac{N}{V \, \const{N_A}}. $$ {#eq:f1-05-conc}
The concentration cares only about crowding, so it is the same in a large vat and in a single cell. The count depends on the volume, so it changes from the vat to the cell. This is why the same reagent at the same concentration is millions of molecules in a test tube and a handful in a bacterium.

@fig:f1-05-molar-to-copies, which you will meet in full in @sec:from-molar-to-copies, draws the two sides of @eq:f1-05-count: a concentration on one axis and a count on the other, joined by the volume of the cell. For now hold the shape of the relation. A count is a concentration times a volume. Halve the volume and you halve the count, at the same concentration. This is the trap in reading a concentration as a count of molecules: the volume is hidden inside it, and a cell is small.

The eye is a poor counter, and a home activity shows why. Food colour is a dye at a known concentration, and water dilutes it. Each tenfold dilution cuts the concentration tenfold, so by @eq:f1-05-count it cuts the count in a drop tenfold. The colour fades and then vanishes. The point of the activity is that the dye molecules do not vanish when the colour does: the count is still large long after the eye calls the water clear.

::: lab lab:f1-05-dilution (Dilute a dye until the colour goes) {kind=home kit=kitchen hazard=0 minutes=30 replicates=3 control="a clear cup of plain water beside the row, to judge the colour against" people=none}
Put one drop of food colour in a clear cup and fill it with water. This is cup one. Take one spoonful from cup one into a second cup and fill it with water: cup two, ten times more dilute. Carry on, spoon from each cup into the next, for about eight cups. Set a cup of plain water at the end to judge against. Write down the cup at which you can no longer see the colour. Now reason with @eq:f1-05-count: a strong food colour is near \qty{1}{mM} in the bottle, and a drop is about \qty{0.05}{mL}, so the first cup holds a vast count of dye molecules. Each cup divides that count by ten. Work out roughly how many dye molecules are still in a drop of the first cup you called clear. You will find it is still in the thousands of billions. The colour goes long before the molecules do.

::: safety
Nothing from this activity is eaten or drunk. Food colour stains cloth and skin, so work over a sink and wear an apron. Pour the cups away and wash your hands after.
:::
:::

::: check chk:f1-05-same-c-different-n
Two cells sit in the same drop of medium, so at the same concentration of a sugar. One cell has twice the volume of the other. Which holds more sugar molecules, and by what factor?
:::

::: check chk:f1-05-rearrange
Write @eq:f1-05-count in words. Then say, without numbers, what happens to the count of molecules in a cell if the concentration stays the same but the cell grows to twice its volume.
:::

::: check chk:f1-05-colour-gone
In the dilution activity the colour vanishes at some cup, yet @eq:f1-05-count says the drop still holds many dye molecules. Explain the gap between what the eye sees and what the count is.
:::
