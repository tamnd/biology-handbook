---
title: A bond costs energy to break
---

Hold a match to a balloon of hydrogen in air and there is a bang. Water forms. In this reaction every bond of the hydrogen is broken, and every bond of the oxygen that takes part. So does the breaking of bonds give the energy of the bang?

Count and see. Volume F2 defined the [[bond-energy]] as the energy that you must *put in* to pull one mole of bonds apart in a gas. A textbook of chemistry gives these mean values [@flowers2019]:

| Bond | Energy to break it, kJ/mol |
| --- | --- |
| O−O | 140 |
| C−N | 290 |
| C−C | 345 |
| P−O | 350 |
| H−H | 436 |
| O−H | 464 |
| O=O | 498 |

All numbers are positive. No bond pays you for breaking it, in this table or outside it.

## What makes the bang

::: example ex:m2-02-bang (Two hydrogens and one oxygen)
Two moles of hydrogen burn with one mole of oxygen, $2\,\mathrm{H_2} + \mathrm{O_2} \rightarrow 2\,\mathrm{H_2O}$.

*Step 1. Pay for the old bonds.* Two H−H bonds and one O=O bond cost $2 \times 436 + 498 = 1370$ kilojoules.

*Step 2. Collect for the new bonds.* Two molecules of water have four O−H bonds. They give $4 \times 464 = 1856$ kilojoules.

*Step 3. Take the difference.* $1370 - 1856 = -486$ kilojoules. The mixture gives this much heat away.
:::

The bang comes from the water that is made. The breaking of the old bonds is the price of entry, and that is why the balloon needs a match. @fig:m2-02-up-and-down shows the two amounts as a climb and a fall.

::: figure fig:m2-02-up-and-down {fig=m2-02-up-and-down width=1 alt="Two diagrams of energy, drawn to one scale. Left, hydrogen and oxygen: an arrow climbs 1,370 kilojoules to the free atoms, and a longer arrow falls 1,856 to water, which lies 486 below the start. Right, ATP and water: an arrow climbs about 800 kilojoules, and another falls by nearly the same amount to ADP and phosphate, which lie 20 below the start, a small step."}
What is paid and what comes back, to one scale. Left: for two moles of water made from hydrogen and oxygen. Right: for one mole of ATP split by water, where the climb and the fall are nearly equal. The heights at the right are estimates from mean bond energies and from the measured heat of the reaction [@flowers2019; @bettendorff2026].
:::

## The same count for ATP

::: definition def:m2-02-adenosine-triphosphate (Adenosine triphosphate) {lean="none: the name of a substance"}
**Adenosine triphosphate**, ATP, is a molecule of adenine and ribose with a tail of three phosphate groups in a row. Without the last phosphate it is adenosine diphosphate, ADP, and without the last two it is adenosine monophosphate, AMP.
:::

You know it from Volume C1 as the coin of the cell. When water takes the last phosphate off, the reaction is a [[hydrolysis]]:

$$ \mathrm{ATP} + \mathrm{H_2O} \rightarrow \mathrm{ADP} + \mathrm{P_i}. $$ {#eq:m2-02-hydrolysis}

Here $\mathrm{P_i}$ is the short name for free phosphate, the mixture of $\mathrm{HPO_4^{2-}}$ and $\mathrm{H_2PO_4^{-}}$ that a cell holds at pH 7. The letter i stands for inorganic. This is the biochemical way to write a reaction: the protons are left out, and the pH is given beside it. The database Rhea writes them in: ATP with four negative charges and water give ADP with three, $\mathrm{HPO_4^{2-}}$ and $\mathrm{H^{+}}$ (RHEA:13065) [@bansal2022].

Which bonds break in this reaction? One bond between phosphorus and oxygen in the tail, and one bond between oxygen and hydrogen in the water. Which are made? One between phosphorus and oxygen, where the OH of the water sits down on the phosphate, and one between oxygen and hydrogen.

The two lists are the same. With a table of mean bond energies the sum is zero. In truth the bond in the tail is a little weaker than the mean, about \qty{334}{kJ/mol} [@bettendorff2026]. That is still a price, and more than ten times the 30 kilojoules that we set out to explain.

And measurement? A calorimeter finds that ATP and water give off about \qty{20}{kJ/mol} of heat when they react [@bettendorff2026]. That is a small remainder of two large amounts, some 800 up and 820 down. The free energy, which counts order as well as heat, falls by a little more: \qty{30.5}{kJ/mol} under standard conditions.

So the table of bonds is the wrong tool. The gain must sit in what the table does not see: what stands *around* those bonds in the whole molecule, and in the water. That is the next section.

## A word about free

Why does the balloon wait for a match, and why does ATP wait? A fall in free energy tells you which way a reaction can go, and not when. ATP keeps well in water at neutral pH, because the first step of the reaction is a climb. In the cell an enzyme lowers that climb, and only at the place where the work is done (Volume M1, Chapter 10). A coin that melted in your pocket would buy nothing.

::: check chk:m2-02-bond-table
A friend says: "The O=O bond holds 498 kJ/mol, so oxygen is full of energy." Correct the sentence.
:::

::: check chk:m2-02-same-bonds
Which bonds are broken and which are made when water splits ADP into AMP and phosphate? What would the table of bonds say about the heat?
:::
