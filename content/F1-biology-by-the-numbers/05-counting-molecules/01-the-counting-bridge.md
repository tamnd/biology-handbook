---
title: The counting bridge
---

You cannot count the molecules in a cell one by one, any more than you can count the grains of sand on a beach. The numbers are too large and the things too small. So a chemist counts by weighing, and a cell biologist counts through a concentration. Both routes cross the same bridge: a fixed exchange rate between a count you can never reach by hand and a quantity you can measure. That rate is Avogadro's number, and the package it counts is the mole.

The [[mole>]] is the chemist's word for a fixed, large number of things, in the way that a dozen is a fixed small number. One mole is about $6.0 \times 10^{23}$ things, whether the things are atoms, molecules, or ions. Since 2019 the mole has been set so that one mole is exactly $6.02214076 \times 10^{23}$ elementary things, a defined number with no uncertainty [@bipm2019]. This count is Avogadro's number, written $\const{N_A}$ in this book.

The reason to carry such a strange number is that it is the exchange rate of the whole trade. A mole of a substance has a mass in grams that you can read off a balance, equal to its molar mass. So a mass gives moles, and moles give a count of molecules. The bridge has three rungs, as @fig:f1-05-counting-bridge shows: grams on one side, molecules on the other, and the mole in the middle joining them.

::: figure fig:f1-05-counting-bridge {fig=f1-05-counting-bridge width=0.8 alt="A bridge with three rungs drawn as three stacked bands joined by arrows that point both ways. The top band is labelled grams, a mass you read off a balance. The middle band is labelled moles, the amount of substance. The bottom band is labelled molecules, the count. The arrow from grams to moles is labelled divide by the molar mass. The arrow from moles to molecules is labelled times Avogadro's number. The arrows back are labelled times the molar mass and divide by Avogadro's number, so the bridge is crossed in either direction. The picture shows that a mass becomes a count, and a count becomes a mass, through the mole."}
The counting bridge. A mass in grams becomes an amount in moles when you divide by the molar mass. An amount in moles becomes a count of molecules when you multiply by Avogadro's number. The bridge runs both ways, so a count becomes a mass just as readily.
:::

Walk the bridge once, from a mass you can see to a count you cannot. A single drop of water is about \qty{0.05}{mL}, so about \qty{0.05}{g}, since water has a density near \qty{1}{g/mL}. The molar mass of water is about \qty{18}{g/mol}. The drop holds a count of molecules far beyond any counting by hand.

::: example ex:f1-05-drop-of-water (How many molecules in one drop of water?)
A drop of water has a mass of about $m = \qty{0.05}{g}$ and water has a molar mass of about $M = \qty{18}{g/mol}$, so the amount of substance in the drop is
$$ n = \frac{m}{M} = \frac{\qty{0.05}{g}}{\qty{18}{g/mol}} = \qty{2.8e-3}{mol}. $$
The count of molecules is the amount multiplied by Avogadro's number,
$$ N = n \, \const{N_A} = \qty{2.8e-3}{mol} \times \const{N_A} = \qty{1.7e21}{}. $$
So one drop of water holds about $\qty{1.7e21}{}$ molecules, a thousand billion billion. No one counts these by hand. The bridge reaches the number from a mass of \qty{0.05}{g} and two benchmarks, the molar mass of water and Avogadro's number.
:::

The lesson is the pattern, not the drop. Every count of molecules in this chapter is reached this way, by crossing from a measured quantity through the mole to a count of molecules. For a mass, the measured quantity is grams and the step is the molar mass. For a cell, the measured quantity is a concentration and the step is a volume, as the next section shows. The middle rung, the mole, is the same in both, and Avogadro's number is the exchange rate that never changes.

::: check chk:f1-05-what-is-a-mole
A friend says "a mole is a unit of mass, like a gram." Correct the friend in one sentence. About how many things are in one mole?
:::

::: check chk:f1-05-bridge-back
A sample holds \qty{3e21}{} molecules of glucose, which has a molar mass of about \qty{180}{g/mol}. Cross the bridge the other way: how many moles is that, and about what mass in grams?
:::

::: check chk:f1-05-why-avogadro
Why is it easier to count molecules through the mole than to count them directly? Name the two measured quantities, one for a dry sample and one for a cell, that let you start the crossing.
:::
