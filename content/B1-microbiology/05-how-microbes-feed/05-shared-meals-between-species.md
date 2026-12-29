---
title: Shared meals between species
---

Before the Second World War, Horace Barker in California described a microbe that lived on ethanol and gave off methane. He named it "Methanobacillus omelianskii", after an earlier worker on methane. For close to thirty years, laboratories studied it as a cell that turns alcohol into gas. It was not one cell. It was two, and neither can do it without the other [@costa2023].

## The culture that fell apart

::: evidence ev:b1-05-two-in-one-culture (One microbe or two?)
*Question.* Does one kind of cell turn ethanol into methane?

*Method.* Marvin Bryant and co-workers grew Barker's culture on hydrogen in place of ethanol for a time, and then gave it ethanol again. They also grew separate colonies from single cells [@costa2023].

*Control.* The culture as it had been was the comparison, and each separated kind was tried by itself.

*Result.* After its time on hydrogen, the culture could no longer use ethanol. The colonies showed why. One kind lived on hydrogen and carbon dioxide, made methane and could do nothing with ethanol. The other, called the S organism, turned ethanol into acetate and hydrogen, and grew poorly by itself. In 1972 Bryant's group showed that hydrogen gas holds the S organism back, and that a maker of methane takes the hydrogen away and lets it grow [@reddy1972].

*Rules out.* No single cell in the culture did the whole. The S organism does not depend on some special gift of its old partner either, for another maker of methane served as well.

*Open.* The S organism was lost later, and such pairs are known from other cultures. In mud there are also pairs that pass on formate, or electrons through solid matter. How much goes by each road is still being studied.
:::

On hydrogen the partner that eats ethanol has nothing to eat. It is thinned out at each transfer until none is left.

::: definition def:b1-05-syntrophy (Syntrophy) {lean="none: a term of ecology"}
In **syntrophy** two species together live on a food that gives neither of them a living by itself. One can take the food apart only if the other keeps its waste scarce.
:::

The word is Greek for "feeding together". *Nitrosomonas europaea* leaves nitrite, and *Nitrobacter winogradskyi* eats it. But the first can live well without the second. The S organism cannot.

## Why one starves with a full plate

The S organism takes ethanol apart:

$$ \mathrm{C_2H_5OH + H_2O \rightarrow CH_3COO^- + H^+ + 2H_2} $$

Under standard conditions this costs energy. The free energy change is \qty{9.6}{kJ/mol}, with the plus sign [@mcinerney2008]. Nothing can live on that. But the number holds for hydrogen at a pressure of \qty{1}{bar}. Take the product away and the reaction pays. The partner in @fig:b1-05-shared-meal does this, and lives on it:

$$ \mathrm{4H_2 + CO_2 \rightarrow CH_4 + 2H_2O} $$

::: mechanism mech:b1-05-shared-meal (How two cells share one meal)
1. Without a partner: the first cell takes electrons from ethanol and puts them on protons. Hydrogen comes out, and acetate. The hydrogen piles up. The reaction then gives no energy any more, and the cell stops in the middle of its food.
2. With a partner: the second cell sits near. It puts the hydrogen on carbon dioxide and gives off methane. So hydrogen is always scarce between them, and each reaction sets energy free.

::: figure fig:b1-05-shared-meal {fig=b1-05-shared-meal width=1 alt="Two panels. In panel a, a grey rod takes in ethanol and gives off acetate, and many pairs of dots, the hydrogen, crowd around its right end. A cross lies on the arrow of ethanol. In panel b the same rod has a longer and thinner rod beside it. A few pairs of dots cross the gap. Carbon dioxide goes into the thin rod, and methane comes out."}
Two cells and one meal. The pairs of dots are hydrogen. In (b) the right cell uses it as fast as the left one makes it. Not to scale.
:::
:::

The hydrogen passes fast because the way is short. In sludge the partners sit in grains, cell against cell.

## A window of hydrogen

Little hydrogen is good for the first cell and bad for the second, because the second one lives on it. So hydrogen must be neither too high nor too low. How narrow is the window? @fig:b1-05-hydrogen-window shows it.

Free energy changes with the amount of hydrogen. Volume F2 gives the rule: at \qty{25}{°C}, each factor of ten in the pressure of a gas counts \qty{5.708}{kJ} for each mole of it. A product that gets scarcer helps a reaction, and a food that gets scarcer hinders it.

::: example ex:b1-05-hydrogen-window (Both gain at one ten-thousandth)
Take hydrogen at \qty{0.0001}{bar}, which is four factors of ten below \qty{1}{bar}. All else stays at standard conditions.

*The first cell* makes two moles of hydrogen for each mole of ethanol:
$$ 9.6 - 2 \times 4 \times 5.708 = -36.1 $$
kilojoules for each mole of ethanol. The sign has turned. Now the meal pays.

*The second cell* uses four moles of hydrogen for each mole of methane. It starts from \qty{-130.3}{kJ} and loses:
$$ -130.3 + 4 \times 4 \times 5.708 = -39.0 $$
kilojoules for each mole of methane. That still pays.

*Check.* Two moles of ethanol feed one mole of methane. The sum is $2 \times (-36.1) - 39.0 = -111.2$ kilojoules. At \qty{1}{bar} it is $2 \times 9.6 - 130.3 = -111.1$. The two agree, up to rounding. So the partner does not add energy to the meal. It moves the border by which the meal is split.
:::

::: figure fig:b1-05-hydrogen-window {fig=b1-05-hydrogen-window width=0.95 alt="A graph with two straight lines. Horizontal axis: the pressure of hydrogen, from ten to the minus seven to one bar. Vertical axis: the free energy change for each mole of methane, from minus 150 to 50 kilojoules. The line of the ethanol eater rises to the right and crosses zero at about 0.14 bar. The line of the methane maker falls to the right and crosses zero at about two millionths of a bar. Between the two crossings lies a shaded window in which both lines are below zero."}
The window of hydrogen. A cell can live only where its line is below zero. Both lines are given for one mole of methane, so for two moles of ethanol. All other substances are at standard conditions.
:::

In real mud the other substances are not at standard conditions either. Hydrogen lies at about \qty{0.00001}{bar} to \qty{0.0001}{bar} where such pairs live. The maker of methane then gets about \qty{16}{kJ} in place of \qty{136}{kJ} for each mole [@sieber2018]. That is near the least that a cell can use. A cell saves up the gain of several rounds as protons outside its membrane. The smallest amount that can be saved in this way is about \qty{20}{kJ} for each mole [@schink1997]. Some measured values lie lower, and nobody knows yet how those cells do it.

Other pairs have a harder food. To take propionate apart costs \qty{76.1}{kJ/mol} under standard conditions, and butyrate \qty{48.3}{kJ/mol} [@mcinerney2008]. Such acids come from ferments everywhere in mud. They can be eaten only where hydrogen is kept lower than one ten-thousandth of a bar. If the cells that take away hydrogen stop, the acids pile up and the mud turns sour.

## Partners in the sea floor

In the year 2000 a team from Germany found little balls in mud from the Pacific floor, where methane seeps up. In the middle of each sat about a hundred archaea, in a shell of bacteria that breathe sulfate [@boetius2000]. The archaea are relatives of the makers of methane. They seem to run the trade backwards and take methane apart, and the bacteria take the electrons. The sum is

$$ \mathrm{CH_4 + SO_4^{2-} \rightarrow HCO_3^- + HS^- + H_2O} $$

It gives little energy, and two species have to share it. In the laboratory such a pair doubles in about seven months [@mcinerney2008]. And yet such cells use up a large part of the methane of the sea floor before it gets to the water.

::: check chk:b1-05-hydrogen-flask
You keep the S organism and its partner in a closed flask with ethanol. Somebody fills the space above with hydrogen gas. Which of the two suffers first, and why does the other suffer later?
:::

::: check chk:b1-05-not-scraps
Why is the pair of *Nitrosomonas europaea* and *Nitrobacter winogradskyi* not called syntrophy in this chapter?
:::
