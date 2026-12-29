---
title: The dissociation constant
---

There is a protein in lentils that holds sugar. It does this badly. You need about \qty{4.3}{mmol/L} of glucose, three quarters of a gram in each litre, before half of them are full (measured at \qty{19.5}{°C} and pH 6.9 [@schwarz1993]).

Myoglobin fills half of its pockets with oxygen at less than a thousandth of that concentration. "Badly" and "well" are poor words for such a gap. This section gives you a number.

## Counting what comes and what goes

Write P for a protein with one pocket, L for its ligand and PL for the two together, the *complex*:

$$ \mathrm{P + L \rightleftharpoons PL}. $$

A bracket means a concentration at balance. So $[\mathrm{P}]$ is the concentration of protein with an empty pocket, $[\mathrm{L}]$ that of the free ligand, and $[\mathrm{PL}]$ that of the complex. (The slanted $P$ of @sec:oxygen-in-red-meat was a pressure.) At [[chemical-equilibrium]] these three are tied together by an [[equilibrium-constant]], as in Volume F2. Biologists write it for the step in which the complex falls apart, as for an acid that gives off its proton.

::: definition def:m1-08-dissociation-constant (Dissociation constant) {lean="none: a term of chemistry, not a statement of mathematics"}
The **dissociation constant** of a complex is the equilibrium constant for its falling apart,
$$ K_\mathrm{d} = \frac{[\mathrm{P}][\mathrm{L}]}{[\mathrm{PL}]}. $$
It is a concentration, and its unit is \unit{mol/L}. A small $K_\mathrm{d}$ means that little ligand is enough, so the protein holds tightly.
:::

In words: multiply the two free ones, divide by the pair.

## From the constant to the curve

The share of pockets in the form PL is $Y = [\mathrm{PL}]/([\mathrm{P}] + [\mathrm{PL}])$. The definition gives $[\mathrm{PL}] = [\mathrm{P}][\mathrm{L}]/K_\mathrm{d}$. Put this in, cancel $[\mathrm{P}]$, and multiply above and below by $K_\mathrm{d}$:

$$ Y = \frac{[\mathrm{L}]}{K_\mathrm{d} + [\mathrm{L}]}. $$

This is the curve of myoglobin again, with a concentration in the place of the pressure. Set $[\mathrm{L}] = K_\mathrm{d}$, and you get one half. So:

> the dissociation constant is the concentration of free ligand at which half of the pockets are full.

::: example ex:m1-08-ten-times (What ten times more does)
Measure the free ligand in units of $K_\mathrm{d}$. For a tenth of it, $Y = 0.1/(1 + 0.1) = 0.091$. For ten times as much, $Y = 10/(1 + 10) = 0.909$. For a hundred times as much, $Y = 100/(1 + 100) = 0.990$.

This answers your first prediction. At the half point you raise the pressure tenfold, and 91 of 100 pockets are full, not all.
:::

Learn three points by heart: 9 percent at a tenth of the constant, 50 percent at the constant, 91 percent at ten times. With them you can sketch the curve of any protein with one pocket. @fig:m1-08-half-point shows them on two kinds of axis. On the right each step to the right means ten times as much. Then a tighter and a weaker protein have the same curve, shifted sideways, and nothing else differs.

::: figure fig:m1-08-half-point {fig=m1-08-half-point width=1 alt="Two graphs of the share of full pockets, 0 to 1. Panel a: free ligand from 0 to 12 times the constant on an even axis, with dots at 0.5 and 0.91. Panel b: an axis in tens, from a hundredth to a thousand. Two curves of the same S shape, one shifted to the right. Dots mark 0.09, 0.5 and 0.91."}
One pocket, two ways to draw it. (a) The free ligand on an even axis. (b) The free ligand on an axis in which each step is a factor of ten. The dashed curve belongs to a protein with a dissociation constant 30 times as large. The curves are calculated from the formula.
:::

The formula also gives a test for the claim of one pocket. To go from 10 to 90 percent, the free ligand must rise from $K_\mathrm{d}/9$ to $9K_\mathrm{d}$, by a factor of $9 \times 9 = 81$. A protein that needs much less is doing something else. Keep this for Chapter 9.

## Always with a temperature

Holding is a balance. The contacts in the pocket lower the energy, but the ligand loses its freedom to be anywhere in the water. Heat shifts the balance, most often towards letting go. For the yeast protein Puf4 and a short piece of RNA, the dissociation constant is \qty{1.4}{pmol/L} at \qty{0}{°C} and \qty{120}{pmol/L} at \qty{25}{°C} [@jarmoskaite2020]. That is a factor of about 86 for 25 degrees. The pH and the salt matter too. So a $K_\mathrm{d}$ with no temperature and no pH is half a fact.

The constant tells you at once how much [[gibbs-free-energy]] the holding is worth. Volume F2 has $\Delta G^\circ = -RT \ln K$. For the step in which the complex forms, $K$ is one over $K_\mathrm{d}$. So $\Delta G^\circ$ is $RT$ times the logarithm of $K_\mathrm{d}$, taken in \unit{mol/L}.

::: example ex:m1-08-worth-of-a-bond (What one hydrogen bond is worth)
At \qty{20}{°C} and pH 7.0, sperm whale myoglobin is half full at \qty{0.9}{µmol/L} of oxygen. With alanine, valine or leucine in the place of histidine 64, the value is on average about \qty{50}{µmol/L} (both calculated from [@birukou2010]).

*The ratio.* $50/0.9 = 56$. The changed protein holds 56 times more weakly.

*The energy.* The difference of the two energies is $RT \ln 56$. At this temperature $RT$ is \qty{2.44}{kJ/mol}, and $2.44 \times \ln 56 = 9.8$. So the hold is weaker by about \qty{9.8}{kJ/mol}.

*Compare.* A covalent bond is worth several hundred. But this small amount moves the half point from 0.9 to 50.
:::

Each factor of ten in $K_\mathrm{d}$ costs the same energy, $RT \ln 10$, about \qty{5.7}{kJ/mol} at \qty{25}{°C}. So one good hydrogen bond, or one that is missing, can move the constant by ten or more.

## Pressure or concentration

For a gas you may give $P_{50}$ or $K_\mathrm{d}$, and [[henrys-law]] turns one into the other. With the solubility of oxygen in the tables of Sander [@sander2015], the \qty{2.39}{mmHg} of horse myoglobin at \qty{37}{°C} become about \qty{3.4}{µmol/L}. That is more than the 0.9 of the example, but this is a horse at \qty{37}{°C}, and that was a whale at \qty{20}{°C}.

::: check chk:m1-08-order-the-three
Three proteins hold the same ligand with dissociation constants of \qty{2}{µmol/L}, \qty{50}{nmol/L} and \qty{1}{mmol/L}. Put them in order, the tightest first. How full is each at \qty{2}{µmol/L} of free ligand?
:::

::: check chk:m1-08-half-a-fact
A paper says: "The protein binds the drug with a dissociation constant of 10 nM." Name three things that you would ask before you compare this with another paper.
:::
