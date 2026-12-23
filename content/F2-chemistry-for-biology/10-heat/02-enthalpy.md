---
title: Enthalpy
---

Most reactions in a laboratory, in a kitchen and in a living body happen in the open, at the steady push of the air: at constant pressure. Under that one condition the heat a reaction gives out or takes in has a special name. It is the enthalpy change of the reaction, and it is the central quantity of this chapter.

Start with the system's store of energy. A system at constant pressure holds a certain amount of energy, counting both the energy of its particles and the work it would take to make room for it against the air. Chemists call this store the enthalpy.

::: definition def:f2-10-enthalpy (Enthalpy) {lean="none: a term of chemistry, not a statement of mathematics"}
The **enthalpy** of a system is its energy at constant pressure, written $H$. Its absolute value cannot be measured, and we never need it. What we measure is the change in enthalpy from the start of a reaction to its end. Enthalpy is an energy, so it is measured in joules; for one mole of reaction, in kilojoules per mole, kJ/mol.
:::

A reaction turns reactants into products. Each has its own enthalpy. The difference between the two is the enthalpy change of the reaction.

::: definition def:f2-10-enthalpy-change (Enthalpy change of a reaction) {lean="none: a term of chemistry, not a statement of mathematics"}
The **enthalpy change of a reaction** $\Delta H$ is the enthalpy of the products minus the enthalpy of the reactants:
$$ \Delta H = H_\mathrm{products} - H_\mathrm{reactants}. $$
At constant pressure it equals the heat the reaction gives out or takes in. It is negative when the products hold less energy than the reactants, so the reaction gives heat out and is exothermic. It is positive when the products hold more, so the reaction takes heat in and is endothermic.
:::

The sign follows the convention of @sec:heat-that-flows. An exothermic reaction, which gives heat out, has a negative $\Delta H$: the system's store fell. An endothermic reaction has a positive $\Delta H$. You can picture this on an enthalpy diagram, with energy running up the page and the reactants and products drawn as two levels. @fig:f2-10-enthalpy-diagram shows the exothermic case.

::: figure fig:f2-10-enthalpy-diagram {fig=f2-10-enthalpy-diagram width=0.8 alt="An enthalpy diagram with energy running up the page. A high level on the left is marked reactants. A low level on the right is marked products. A downward arrow joins the two and is labelled enthalpy change delta H, negative, heat given out. A note says because the products sit lower, the reaction is exothermic. A faint dashed level even higher is marked reactants for an endothermic reaction, with a small upward arrow, to show the other case."}
An enthalpy diagram for an exothermic reaction. The reactants sit high and the products low. The drop from one to the other is the enthalpy change $\Delta H$, counted negative because the products hold less energy. That lost energy leaves the system as heat. For an endothermic reaction the products would sit higher than the reactants, and $\Delta H$ would be positive.
:::

## Reading enthalpy from bonds

Where does the drop come from? From the bonds, as @sec:the-cost-of-breaking set out in Chapter 3. A reaction breaks the bonds of the reactants, which costs energy, and makes the bonds of the products, which gives energy back. Building on [[bond-energy]], the enthalpy change is close to the energy to break the old bonds minus the energy given back making the new ones. This is the rule of @sec:the-cost-of-breaking, now named. It is a good estimate, not an exact value, because the bond energies in a table are averages taken over many molecules. Work one case through: the burning of methane, the main gas of a kitchen flame.

::: example ex:f2-10-methane (The enthalpy change of burning methane)
Methane burns in oxygen to carbon dioxide and water: $\mathrm{CH_4} + 2\,\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\,\mathrm{H_2O}$, with the water as vapour. Use these average bond energies [@flowers2019]: C-H \qty{413}{kJ/mol}, O=O \qty{498}{kJ/mol}, C=O \qty{799}{kJ/mol}, O-H \qty{463}{kJ/mol}.

First break the bonds of the reactants: four C-H bonds in the methane and two O=O bonds in the oxygen.
$$ 4 \times \qty{413}{kJ/mol} + 2 \times \qty{498}{kJ/mol} = \qty{2648}{kJ/mol}. $$
Then make the bonds of the products: two C=O bonds in the carbon dioxide and four O-H bonds in the two water molecules.
$$ 2 \times \qty{799}{kJ/mol} + 4 \times \qty{463}{kJ/mol} = \qty{3450}{kJ/mol}. $$
The enthalpy change is the first minus the second.
$$ \Delta H \approx \qty{2648}{kJ/mol} - \qty{3450}{kJ/mol} = \qty{-802}{kJ/mol}. $$
The answer is negative, so burning methane is exothermic, as a kitchen flame plainly is. More energy came back from making the strong bonds of carbon dioxide and water than was spent breaking the bonds of methane and oxygen. The energy did not come from breaking the bonds of methane. It came from making the new, stronger bonds. @fig:f2-10-bond-to-enthalpy draws the two steps as a climb and a longer fall.
:::

::: figure fig:f2-10-bond-to-enthalpy {fig=f2-10-bond-to-enthalpy width=0.9 alt="An energy diagram with three levels for burning methane. The lowest left level is the reactants, methane and oxygen. An upward arrow climbs to a high middle level, the free atoms, labelled break all bonds, costs 2648 kilojoules per mole. A longer downward arrow falls from the high level to a low right level, the products carbon dioxide and water, labelled make all bonds, gives back 3450 kilojoules per mole. The products end lower than the reactants by 802 kilojoules per mole, marked as the enthalpy change delta H."}
Burning methane as a climb and a fall. First every bond of the reactants breaks, which lifts the atoms to a high level and costs \qty{2648}{kJ/mol}. Then the bonds of the products form, a longer fall that gives back \qty{3450}{kJ/mol}. The fall beats the climb, so the products end \qty{802}{kJ/mol} below the start. That drop is the enthalpy change.
:::

::: check chk:f2-10-sign-from-diagram
On an enthalpy diagram the products of a reaction sit above the reactants. Is $\Delta H$ positive or negative, and is the reaction exothermic or endothermic?
:::

::: check chk:f2-10-bonds-estimate
In a reaction the bonds broken take in \qty{1500}{kJ/mol} and the bonds made give back \qty{1700}{kJ/mol}. Estimate $\Delta H$, and say whether the reaction gives heat out or takes it in.
:::

::: check chk:f2-10-why-approx
Why is the enthalpy change found from a table of bond energies only an estimate, not an exact value? Answer in one sentence.
:::
