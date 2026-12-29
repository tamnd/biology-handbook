---
title: Food gives up its electrons
---

A candle and a person both use up oxygen. Before you compare the two, measure them.

::: estimate est:m2-03-candle-person (Which takes more oxygen, a candle or a person?)
*The candle.* A straight paraffin candle about two centimetres thick lost 0.105 grams of wax in a minute [@hamins2005]. Take the wax as $\mathrm{C_{25}H_{52}}$, a middle size among the molecules of paraffin. One mole has a mass of 353 grams, so 0.105 grams are 0.30 millimoles. Burning one mole takes 38 moles of oxygen. So the candle takes $0.30 \times 38 \approx 11$ millimoles of oxygen in a minute.

*The person.* A group of 769 adults at rest used on average 2.6 millilitres of oxygen for each kilogram in a minute [@byrne2005]. For a person of 65 kilograms this is 169 millilitres. A mole of gas fills about 22.4 litres at zero degrees, so this is about 7.5 millimoles in a minute.

*Compare.* $11/7.5 \approx 1.5$. One candle takes about one and a half times the oxygen of one resting person.
:::

What does the oxygen do in each? It takes electrons. In F2 you learned that burning is a [[redox-reaction|redox reaction]]: the fuel gives electrons, and oxygen takes them. So the fair question about a fuel is how many electrons it has to give.

## Count them carbon by carbon

The [[oxidation-number|oxidation number]] does the counting. In carbon dioxide the carbon stands at $+4$. It has no more electrons to give, so this is the bottom of the count. In methane it stands at $-4$. To go from there to carbon dioxide it must give up 8 electrons, and no carbon can give more.

So a rule: **the electrons that a carbon can give are 4 minus its oxidation number.** You do not even need the oxidation number. Start each carbon with 4 electrons. Add 1 for each hydrogen on it. Take away 1 for each bond to oxygen or nitrogen, and count a double bond twice. A bond to another carbon changes nothing.

Try it on a middle carbon of glucose. It has one hydrogen, one bond to oxygen and two bonds to carbon: $4 + 1 - 1 = 4$. A middle carbon of a [[fatty-acid|fatty acid]] has two hydrogens and two bonds to carbon: $4 + 2 = 6$. @fig:m2-03-electron-axis puts whole molecules on one axis.

::: figure fig:m2-03-electron-axis {fig=m2-03-electron-axis width=1 alt="Four rows of dots over an axis from 0 to 8, the electrons that a carbon can give. Carbon dioxide: one dot at 0. Glucose: one at 3, four at 4, one at 5. Palmitic acid: one at 1, fourteen at 6, one at 7. Methane: one at 8."}
Each dot is one carbon atom. Its place on the axis is the number of electrons that it can give on the way to carbon dioxide. The carbons of sugar sit in the middle, and nearly all the carbons of a fatty acid sit close to methane.
:::

Look at the two middle rows. The six carbons of glucose give 24 electrons, 4 each on average. The sixteen carbons of palmitic acid give 92, which is 5.75 each. A carbon of sugar already carries oxygen, so it is half of the way to carbon dioxide before you eat it. A carbon of fat has hardly started.

::: check chk:m2-03-count-ethanol
Ethanol is $\mathrm{CH_3CH_2OH}$. How many electrons can each of its two carbons give? Is it closer to sugar or to fat?
:::

## From electrons to oxygen

One oxygen molecule takes 4 electrons and becomes 2 water. So you can go from the count of electrons to the oxygen in one step, and you can go from the formula to the count.

::: proposition prop:m2-03-oxygen-from-formula (Oxygen from a formula) {lean="none: a count of atoms in a balanced equation of chemistry, done in the proof"}
Let one mole of a compound $\mathrm{C}_c\mathrm{H}_h\mathrm{O}_o\mathrm{N}_n$ burn completely to carbon dioxide and water, and let its nitrogen leave as ammonia. Then it gives $4c + h - 2o - 3n$ moles of electrons, and it takes $(4c + h - 2o - 3n)/4$ moles of $\mathrm{O_2}$.
:::

::: proof
Balance the atoms. The $c$ carbons leave as $c$ molecules of $\mathrm{CO_2}$. The $n$ nitrogens leave as $n$ molecules of $\mathrm{NH_3}$ and take $3n$ hydrogens with them. The other $h - 3n$ hydrogens leave as $(h - 3n)/2$ molecules of water. The products hold $2c + (h - 3n)/2$ atoms of oxygen. The compound brought $o$ of them, so $2c + (h - 3n)/2 - o$ atoms come from the air. That is half as many molecules, $(4c + h - 3n - 2o)/4$. Each molecule of $\mathrm{O_2}$ takes 4 electrons on its way to water or carbon dioxide, since each of its atoms goes from 0 to $-2$. Multiply by 4 and you have the electrons.
:::

::: example ex:m2-03-palmitic-oxygen (One mole of palmitic acid)
Palmitic acid is $\mathrm{C_{16}H_{32}O_2}$.

*Electrons.* $4 \times 16 + 32 - 2 \times 2 = 92$.

*Oxygen.* $92/4 = 23$ moles.

*Carbon dioxide.* 16 moles, one for each carbon.

*The ratio.* $16/23 \approx 0.70$ moles of carbon dioxide for each mole of oxygen.

For glucose the same steps give 24 electrons, 6 oxygen, 6 carbon dioxide and a ratio of 1.0.
:::

So a body that burns fat breathes out less carbon dioxide for each oxygen than a body that burns sugar. A meter at the mouth can tell the two fuels apart without a look at the food. The lab of this chapter, in @sec:count-the-electrons-on-paper, takes this further.

::: check chk:m2-03-ratio-reading
A person at rest gives out 0.78 moles of carbon dioxide for each mole of oxygen. Which fuel do they burn: sugar, fat or both? What have you left out of your answer?
:::

## The heat follows the electrons

Burn different fuels in a [[calorimetry|calorimeter]] and divide the heat by the electrons, not by the mass.

| Fuel | Heat of burning, kJ/mol | Electrons for each molecule | Heat for each mole of electrons, kJ |
| --- | --- | --- | --- |
| methane | 890 | 8 | 111 |
| glucose | 2,803 | 24 | 117 |
| palmitic acid | 9,978 | 92 | 108 |

The value for glucose is the one of F2 [@atkins2016]. The other two were measured in calorimeters [@nistwebbook; @swain1964]. In all three the water ends as a liquid. (With water as a gas methane gives about 800, the value that F2 worked out from the bonds.) A mole of palmitic acid gives 3.6 times the heat of a mole of glucose. But each mole of electrons gives nearly the same: from 108 to 117 kilojoules. In all three cases they end on oxygen, and they come from bonds of carbon and hydrogen that hold them about equally well.

That is why this volume follows electrons. Count what a food can give, and you know within a tenth how much energy its burning can set free.

A candle hands all of these electrons to oxygen in one place, the flame. A cell takes them off the food two at a time, in many steps, and in most of these steps no oxygen is near. What takes them is a small molecule.
