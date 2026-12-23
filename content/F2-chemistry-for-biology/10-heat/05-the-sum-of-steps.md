---
title: The sum of steps
---

Some enthalpy changes are hard to measure on their own. Take the burning of carbon to carbon monoxide, $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$. You cannot run it cleanly: give carbon a little oxygen and you get a mixture of carbon monoxide and carbon dioxide, never the one by itself. So its enthalpy change cannot be read straight from a calorimeter. Yet it has a definite value, and you can find it without ever running the reaction. The way through is a rule found by Germain Hess in 1840.

::: definition def:f2-10-hess-law (Hess's law) {lean="none: a law of chemistry, stated here in words"}
**Hess's law** says that the enthalpy change of a reaction is the same whatever route the reaction takes, in one step or in many. So if a reaction can be written as the sum of two or more steps, its enthalpy change is the sum of the enthalpy changes of those steps.
:::

The reason is that enthalpy is a state function: it depends only on the state a system is in, not on how it got there. The products hold a fixed enthalpy and the reactants hold a fixed enthalpy, so the difference between them, the enthalpy change, is fixed too. The path does not matter. It is like the height climbed between two towns: the same whether you take the short steep road or the long gentle one, because it depends only on where you start and where you end.

This lets you build the reaction you want out of reactions you know. Two reactions with carbon and oxygen are easy to measure, and from them the hard one follows.

::: example ex:f2-10-hess-co (The enthalpy change of burning carbon to carbon monoxide)
Two enthalpy changes are known from the calorimeter [@flowers2019]:

- burning carbon fully to carbon dioxide, $\mathrm{C} + \mathrm{O_2} \rightarrow \mathrm{CO_2}$, gives \qty{-394}{kJ/mol};
- burning carbon monoxide to carbon dioxide, $\mathrm{CO} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO_2}$, gives \qty{-283}{kJ/mol}.

The reaction you want, $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$, is the first reaction with the second run backwards: burn carbon all the way to carbon dioxide, then step back from carbon dioxide to carbon monoxide. Running a reaction backwards flips the sign of its enthalpy change. So by Hess's law the enthalpy change you want is the first minus the second.
$$ \qty{-394}{kJ/mol} - (\qty{-283}{kJ/mol}) = \qty{-111}{kJ/mol}. $$
So $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$ gives \qty{-111}{kJ/mol}, a reaction nobody can run cleanly, measured without running it at all. @fig:f2-10-hess-cycle draws the three reactions as a triangle: the two routes from carbon to carbon dioxide give out the same total.
:::

::: figure fig:f2-10-hess-cycle {fig=f2-10-hess-cycle width=0.9 alt="A triangle of three energy levels for burning carbon. The top level is carbon plus oxygen. A long arrow down the right side goes straight to the bottom level, carbon dioxide, marked minus 394 kilojoules per mole. On the left, two shorter arrows pass through a middle level, carbon monoxide: the first from the top to the middle marked minus 111 kilojoules per mole, the second from the middle to the bottom marked minus 283 kilojoules per mole. The two left steps add to the one right step."}
The two routes from carbon to carbon dioxide. The direct route gives \qty{-394}{kJ/mol}. The route through carbon monoxide gives \qty{-111}{kJ/mol} and then \qty{-283}{kJ/mol}, which add to the same \qty{-394}{kJ/mol}. The missing step, carbon to carbon monoxide, must therefore be \qty{-111}{kJ/mol}.
:::

## Why this matters for life

Hess's law is the reason behind Lavoisier's guinea pig. A cell does not burn its food in one hot step. It takes a molecule of sugar apart in a long chain of small, gentle reactions, each giving up a little energy that the cell can catch and store. A flame takes the same sugar apart in one violent step. The two routes could hardly look more different. Yet by Hess's law the total enthalpy change is the same. The start is one [[mole>]] of glucose and six of oxygen; the end is six moles of carbon dioxide and six of water. Both routes share that start and that end.

That total is about \qty{-2803}{kJ/mol} of glucose, whether the glucose burns in air or is used in the body [@atkins2016]. @fig:f2-10-glucose-paths draws the two routes to the same end. This is why Atwater could measure the fuel value of a food by burning it, and trust that the body gets the same energy: the heat does not depend on the path. It is the quiet justification for every Calorie on every food label.

::: figure fig:f2-10-glucose-paths {fig=f2-10-glucose-paths width=0.9 alt="An energy diagram with two levels. The high level on the left is glucose plus oxygen. The low level on the right is carbon dioxide plus water. One route is a single long arrow straight down, labelled burning in air, one violent step. The other route is a staircase of many small downward steps between the same two levels, labelled in the cell, many small steps. Both routes start and end at the same levels, and a bracket on the right marks the same enthalpy change, minus 2803 kilojoules per mole, for both."}
Two routes from glucose to carbon dioxide and water. A flame takes one long drop; a cell takes many small steps, catching energy along the way. Both start and end at the same levels, so by Hess's law both give out the same total, about \qty{-2803}{kJ/mol}.
:::

::: evidence ev:f2-10-same-heat (The body gives out the heat its food gives when burned)
*Question.* Does a food give the body the same energy it gives when it is burned in air?

*Method.* Lavoisier and Laplace compared the heat of a live guinea pig with the heat of burning charcoal that gave off the same carbon dioxide [@lavoisier1789]. A century later Atwater burned foods in a bomb calorimeter and, in a room-sized respiration calorimeter, measured the heat a person living on those foods gave out [@atwater1900].

*Control.* The ice calorimeter was read with no animal and no fire inside, to measure the ice that melted on its own.

*Result.* The heat the body gave out matched the heat of burning, within the error of the measurement.

*Rules out.* It rules out the idea that a living body makes or destroys energy, or that slow metabolism yields a different total from fast burning.

*Open.* The heat on its own does not reveal the many steps the body takes between the food and the final carbon dioxide and water.
:::

So the enthalpy change tells you how much heat a reaction gives out, by the shortest or the longest road alike. It does not, on its own, tell you whether the reaction will run at all. For that you need a second idea, entropy, and the two together make the [[gibbs-free-energy>|Gibbs free energy]] of Chapter 11, which decides the direction of a reaction. Enthalpy is the energy; the next chapter asks which way it drives.

::: check chk:f2-10-state-function
Enthalpy is a state function. Explain what this means, and why it is the reason Hess's law works.
:::

::: check chk:f2-10-hess-add
Reaction A gives \qty{-286}{kJ/mol} and reaction B gives \qty{-242}{kJ/mol}. If a reaction C is A followed by B run backwards, what is the enthalpy change of C?
:::

::: check chk:f2-10-glucose-path
Burning glucose in a flame and using it in the body give the same enthalpy change. Which law tells you this, and what feature of the start and end states is the reason?
:::
