---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Give free energy changes with their units and their sign, and ask of each result: does a negative $\Delta G$ mean the reaction runs by itself, and a positive one that it does not?

::: exercise exr:f2-11-spontaneous {level=1 kind=context}
For each change, say whether it is spontaneous, and whether it gives heat out or takes heat in.

1. A struck match burns to the end.
2. The salt in an instant cold pack dissolves and the pack grows cold.
3. A drop of ink spreads evenly through a glass of water.
4. An evenly coloured glass of water gathers its ink back into one drop.
:::

::: exercise exr:f2-11-arrangements {level=1 kind=computation}
A box is split into two halves. Five gas particles are free to move in it, each as likely to be in the left half as in the right.

1. How many arrangements of the five particles are there in all?
2. How many of these have all five on one side?
3. What is the chance of finding all five on one side? Check it against $2^{1-N}$.
:::

::: exercise exr:f2-11-surroundings {level=1 kind=computation}
A reaction gives out \qty{90}{kJ} of heat to its surroundings at \qty{300}{K}, so its enthalpy change is \qty{-90}{kJ/mol}.

1. Use $\Delta S_\mathrm{surroundings} = -\Delta H / T$ to find the entropy change of the surroundings.
2. Is it positive or negative? Say in one sentence why an exothermic reaction raises the entropy of its surroundings.
:::

::: exercise exr:f2-11-free-energy {level=2 kind=computation}
A reaction has $\Delta H = \qty{+50}{kJ/mol}$ and $\Delta S = \qty{+150}{J/(mol K)}$.

1. Work out $\Delta G$ at \qty{300}{K}. Does the reaction run by itself at this temperature?
2. Work out $\Delta G$ at \qty{400}{K}. Does it run by itself now?
3. Which of the four cases of @fig:f2-11-sign-chart is this, and what does raising the temperature do?
:::

::: exercise exr:f2-11-boiling {level=2 kind=computation}
Boiling water, $\mathrm{H_2O(l)} \rightarrow \mathrm{H_2O(g)}$, takes in $\Delta H = \qty{40.7}{kJ/mol}$ and raises the entropy by $\Delta S = \qty{109}{J/(mol K)}$.

1. Find the temperature at which $\Delta G = 0$ for boiling, by setting $\Delta H = T\,\Delta S$.
2. What everyday temperature is this?
3. Above this temperature, which way does the change run by itself, and why?
:::

::: exercise exr:f2-11-sign-chart {level=2 kind=context}
Put each reaction in one of the four cases of @fig:f2-11-sign-chart, and say at which temperatures it is spontaneous.

1. Hydrogen peroxide breaks down to water and oxygen gas: gives out heat, makes a gas.
2. Water freezes to ice: gives out heat, lowers the entropy.
3. Limestone, $\mathrm{CaCO_3}$, breaks down to lime and carbon dioxide gas: takes heat in, makes a gas.
4. A reaction that takes heat in and lowers the entropy.
:::

::: exercise exr:f2-11-coupling {level=2 kind=computation}
The breakdown of one ATP gives $\Delta G = \qty{-30.5}{kJ/mol}$.

1. An uphill reaction has $\Delta G = \qty{+25}{kJ/mol}$. Coupled to one ATP, what is the total, and does the pair run?
2. A second uphill reaction has $\Delta G = \qty{+40}{kJ/mol}$. Coupled to one ATP, does it run?
3. How many ATP must it be coupled to so that it runs? Give the total for that number.
:::

::: exercise exr:f2-11-mess {level=1 kind=context}
A friend says "entropy is only how messy a thing is, so my untidy room has more entropy than a tidy one."

1. Say what entropy counts.
2. Give one reason a messy room does not have more entropy than a tidy one.
3. Give one change that truly raises the entropy, and say why.
:::

::: exercise exr:f2-11-transitions {level=3 kind=estimation}
Water melts at \qty{273}{K} and boils at \qty{373}{K}. The two changes have $\Delta H_\mathrm{melt} = \qty{6.01}{kJ/mol}$ with $\Delta S_\mathrm{melt} = \qty{22.0}{J/(mol K)}$, and $\Delta H_\mathrm{boil} = \qty{40.7}{kJ/mol}$ with $\Delta S_\mathrm{boil} = \qty{109}{J/(mol K)}$.

1. Show that each transition temperature is $T = \Delta H / \Delta S$, and check both numbers.
2. Boiling takes far more heat than melting, yet happens at a higher temperature, not a lower one. Explain why, using $\Delta G = \Delta H - T\,\Delta S$.
3. Both changes take heat in and raise the entropy. Say why each runs only above its own temperature, not below.
:::

::: exercise exr:f2-11-life {level=3 kind=estimation}
A living body holds a low-entropy order yet obeys the second law. An adult uses about \qty{10}{MJ} of food energy a day, and spends it as ATP, each ATP carrying about \qty{50}{kJ/mol} of free energy in the cell.

1. Explain how a body can grow more ordered without breaking the second law.
2. Estimate how many moles of ATP-worth of free energy a day's food can pay for. Using an ATP molar mass of about \qty{507}{g/mol}, estimate the mass of ATP this stands for, and compare it with the mass of an adult.
3. Trace the free energy that holds your order back to its first source. Name that source.
:::
