---
title: Free energy
---

The second law decides the direction, but it asks you to track two entropy changes at once: the system's and the surroundings'. For a reaction in a flask this is clumsy. You would rather look at the system by itself, where the reaction is, and read the direction from it. Josiah Willard Gibbs found how, in a long memoir published from 1875 to 1878 [@gibbs1878]. His trick is to fold the surroundings' entropy back into a quantity that belongs to the system.

Start from the second law and the surroundings' entropy of @sec:the-second-law. For a spontaneous change at constant temperature and pressure,

$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{system} - \frac{\Delta H}{T} > 0. $$

Multiply through by $-T$, a positive number, which flips the sign of the inequality:

$$ -T\,\Delta S_\mathrm{total} = \Delta H - T\,\Delta S_\mathrm{system} < 0. $$

The quantity on the left is given a name and a symbol. It is built only from the system's own enthalpy change and entropy change, with no mention of the surroundings.

::: definition def:f2-11-gibbs-free-energy (Gibbs free energy) {lean="none: a term of chemistry, not a statement of mathematics"}
The **Gibbs free energy** of a system is $G = H - TS$, built from its enthalpy $H$, its temperature $T$ and its entropy $S$. For a reaction at constant temperature and pressure its change is
$$ \Delta G = \Delta H - T\,\Delta S, $$
where $\Delta H$ is the [[enthalpy|enthalpy change]] and $\Delta S$ the [[entropy|entropy change]] of the system. Because $\Delta G = -T\,\Delta S_\mathrm{total}$, the sign of $\Delta G$ is the opposite of the sign of the total entropy change. A reaction is spontaneous when $\Delta G$ is negative, poised when $\Delta G$ is zero, and not spontaneous when $\Delta G$ is positive. The free energy is an energy, measured in kJ/mol.
:::

This one quantity carries the whole of the second law in a form you can read off the system. When $\Delta G$ is negative, the total entropy of the world rises, and the reaction runs forwards by itself. When $\Delta G$ is positive, the reaction runs backwards by itself, and the forward reaction needs help. When $\Delta G$ is zero, the reaction is balanced, poised to go neither way: this is the state of [[chemical-equilibrium>]], the subject of Chapter 13. A negative $\Delta G$ is called exergonic, and a positive one endergonic, the free-energy twins of exothermic and endothermic.

## The two terms pull against each other

Look at the two terms of $\Delta G = \Delta H - T\,\Delta S$. The enthalpy term favours a reaction that gives out heat, with a negative $\Delta H$. The entropy term favours a reaction that raises the system's entropy, with a positive $\Delta S$, and its pull grows with the temperature $T$. The direction depends on which term wins, and that can depend on the temperature. @fig:f2-11-sign-chart sets out the four cases.

::: figure fig:f2-11-sign-chart {fig=f2-11-sign-chart width=0.85 alt="A two by two table. The columns are delta H negative, heat out, and delta H positive, heat in. The rows are delta S positive, entropy up, and delta S negative, entropy down. The top-left cell, delta H negative and delta S positive, reads spontaneous at every temperature. The bottom-right cell, delta H positive and delta S negative, reads spontaneous at no temperature. The top-right cell, delta H positive and delta S positive, reads spontaneous at high temperature, entropy wins. The bottom-left cell, delta H negative and delta S negative, reads spontaneous at low temperature, enthalpy wins."}
The four cases of $\Delta G = \Delta H - T\,\Delta S$. If a reaction gives out heat and raises entropy, $\Delta G$ is negative at every temperature, and it always runs. If it takes heat in and lowers entropy, it never runs. In the two mixed cases the temperature decides: a high temperature lets the entropy term win, a low one lets the enthalpy term win.
:::

The two mixed cases are the interesting ones, because a change of temperature can switch the direction. Water shows it. Melting takes heat in, so $\Delta H$ is positive, and it raises the entropy, so $\Delta S$ is positive: it is the top-right case, spontaneous only when the temperature is high enough. There is one temperature where $\Delta G$ is exactly zero, and it is the melting point.

::: example ex:f2-11-ice (The temperature at which ice melts)
Melting one mole of ice, $\mathrm{H_2O(s)} \rightarrow \mathrm{H_2O(l)}$, takes in $\Delta H = \qty{6.01}{kJ/mol}$ and raises the entropy by $\Delta S = \qty{22.0}{J/(mol K)}$ [@atkins2016]. The free energy change at a temperature $T$ is
$$ \Delta G = \Delta H - T\,\Delta S = \qty{6010}{J/mol} - T \times \qty{22.0}{J/(mol K)}. $$
Set $\Delta G = 0$ to find the temperature where melting is poised to go neither way:
$$ T = \frac{\qty{6010}{J/mol}}{\qty{22.0}{J/(mol K)}} = \qty{273}{K}, $$
which is 0 degrees Celsius. Above \qty{273}{K} the entropy term wins, $\Delta G$ is negative, and ice melts by itself. Below it the enthalpy term wins, $\Delta G$ is positive for melting, so water freezes by itself instead. The free energy predicts the melting point of water from two measured numbers, and it answers the second predict question: temperature decides the switch, at \qty{273}{K} for water. @fig:f2-11-ice-melting draws $\Delta G$ falling through zero as the temperature rises.
:::

::: figure fig:f2-11-ice-melting {fig=f2-11-ice-melting width=0.8 alt="A graph with temperature in kelvin along the bottom and the free energy change of melting, delta G, up the side, with a horizontal line at delta G equals zero. A straight line slopes downward from upper left to lower right, crossing the zero line at 273 kelvin. To the left of 273, where delta G is positive, the region is marked ice is stable, melting does not run. To the right, where delta G is negative, the region is marked water is stable, ice melts. The crossing point at 273 kelvin is marked the melting point, delta G equals zero."}
The free energy change of melting ice against temperature. The line slopes down because the entropy term $-T\,\Delta S$ grows with temperature. It crosses zero at \qty{273}{K}, the melting point. Below that temperature $\Delta G$ is positive and ice does not melt; above it $\Delta G$ is negative and ice melts by itself.
:::

The free energy is the answer the chapter has been building towards. It joins the heat of Chapter 10 and the entropy of @sec:counting-arrangements into a single number whose sign gives the direction of any reaction at a fixed temperature and pressure. It is also the quantity a living cell must watch and, where the sign is wrong, pay to change. That payment is the subject of @sec:paying-for-the-unfavourable-step.

::: check chk:f2-11-sign
A reaction has $\Delta H = \qty{-40}{kJ/mol}$ and $\Delta S = \qty{+50}{J/(mol K)}$. Is $\Delta G$ negative at room temperature? Is the reaction spontaneous? Say which of the four cases it is.
:::

::: check chk:f2-11-compute
A reaction has $\Delta H = \qty{+30}{kJ/mol}$ and $\Delta S = \qty{+100}{J/(mol K)}$ at \qty{300}{K}. Work out $\Delta G$, and say whether the reaction runs by itself at this temperature.
:::

::: check chk:f2-11-crossover
A reaction takes heat in and raises the entropy. Explain why raising the temperature can switch it from not spontaneous to spontaneous, using $\Delta G = \Delta H - T\,\Delta S$.
:::
