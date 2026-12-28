---
title: The reply to a change
---

A system at equilibrium is settled, but it is not fixed in place. Push it, and it moves. Add more reactant, squeeze it into a smaller space, or warm it, and the balance shifts to a new mixture. In 1884 the French chemist Henry Le Chatelier set down a simple rule for which way it shifts [@atkins2016]. The rule is one of the most useful in chemistry, because it lets you predict the answer without any calculation.

::: definition def:f2-13-le-chateliers-principle (Le Chatelier's principle) {lean="none: a term of chemistry, not a statement of mathematics"}
**Le Chatelier's principle** says that when a system at equilibrium is disturbed by a change in concentration, pressure or temperature, the equilibrium shifts in the direction that reduces the change. The system answers a push by partly undoing it.
:::

The idea is the reaction quotient of @sec:the-reaction-quotient. A disturbance moves $Q$ away from $K$. The reaction then runs the way that brings $Q$ back to $K$. Le Chatelier's principle is the short way to say which way that is. Take the three kinds of push in turn.

## A change in concentration

Add more of a reactant to a settled mixture. Now there is extra reactant, so $Q$ drops below $K$, and the reaction runs forwards to make more product until $Q$ climbs back to $K$. The system uses up some of what you added. Take a product away and the same logic runs the other way: $Q$ rises above $K$, and the reaction runs backwards to replace the product you removed. @fig:f2-13-le-chatelier draws both cases for the reaction $\mathrm{A} + \mathrm{B} \rightleftharpoons \mathrm{C}$.

::: figure fig:f2-13-le-chatelier {fig=f2-13-le-chatelier width=0.95 alt="Two panels for the reaction A plus B gives C. In the left panel, labelled add reactant, a hand drops extra A and B onto the left pan of a balance beam; an arrow shows the beam tipping so the reaction runs to the right, making more C. In the right panel, labelled raise the pressure, a piston squeezes the gas into a smaller space, with nine molecules before and seven after; because the right side has fewer gas molecules, an arrow shows the reaction running to the right, towards the side with fewer molecules. A note under both reads the system shifts to reduce the change."}
Le Chatelier's principle for two kinds of push. Left: add more reactant, and the reaction runs forwards to use some of it up. Right: squeeze a gas mixture into a smaller space, and the reaction runs towards the side with fewer gas molecules, which eases the crowding. In each case the system shifts in the direction that reduces the disturbance.
:::

## A change in pressure

Pressure matters for reactions between gases, where the two sides of the equation may have different numbers of gas molecules. Squeeze the mixture into a smaller space and you raise the pressure. The system answers by shifting towards the side with fewer gas molecules, because fewer molecules take up less room and so lower the pressure again. For $\mathrm{N_2} + 3\,\mathrm{H_2} \rightleftharpoons 2\,\mathrm{NH_3}$ the left side has four gas molecules and the right side has two, so a squeeze drives the reaction towards ammonia. If both sides have the same number of gas molecules, a change in pressure shifts nothing.

Both of these pushes, a change in concentration and a change in pressure, move $Q$ while leaving $K$ untouched. The system shifts to a new mixture, but the target $K$ is the same as before. A warming is different.

## A change in temperature

Temperature is the one push that changes $K$ itself. The reason is the tie $\Delta G^\circ = -RT \ln K$ from @sec:the-reaction-quotient: the target depends on the temperature. To see which way, treat the heat of the reaction as if it were a substance in the equation, using the [[enthalpy|enthalpy change]] of Chapter 10.

- An exothermic reaction gives out heat, so you can write heat as a product: $\text{reactants} \rightleftharpoons \text{products} + \text{heat}$. Warming the mixture adds heat to the product side, so the reaction shifts backwards, and $K$ falls. An exothermic reaction goes less far when it is hotter.
- An endothermic reaction takes heat in, so heat sits on the reactant side: $\text{reactants} + \text{heat} \rightleftharpoons \text{products}$. Warming adds heat to the reactant side, so the reaction shifts forwards, and $K$ rises. An endothermic reaction goes further when it is hotter.

@fig:f2-13-temperature-shift shows the two cases. This is why temperature, of the three pushes, is the one that moves the equilibrium constant and not only the mixture.

::: figure fig:f2-13-temperature-shift {fig=f2-13-temperature-shift width=0.9 alt="Two small graphs side by side, each with temperature along the bottom and the equilibrium constant K up the side. The left graph, labelled exothermic reaction, heat on the right, shows K falling as temperature rises. The right graph, labelled endothermic reaction, heat on the left, shows K rising as temperature rises. Under each graph a line of the reaction is drawn with the word heat placed on the product side for the exothermic case and on the reactant side for the endothermic case."}
How the equilibrium constant answers a change in temperature. For an exothermic reaction, heat is a product, so warming shifts the balance back and $K$ falls. For an endothermic reaction, heat is a reactant, so warming shifts the balance forwards and $K$ rises. Concentration and pressure move only the mixture; temperature moves the constant.
:::

::: example ex:f2-13-ammonia (Pushing the ammonia reaction)
Ammonia is made from nitrogen and hydrogen: $\mathrm{N_2} + 3\,\mathrm{H_2} \rightleftharpoons 2\,\mathrm{NH_3}$, and the forward reaction is exothermic. A works wants as much ammonia as it can get. Le Chatelier's principle gives three handles.

1. Pressure. The left side has four gas molecules and the right side two, so a high pressure drives the reaction towards ammonia. The works runs at high pressure.
2. Concentration. Remove the ammonia as it forms, by cooling it to a liquid, and the reaction keeps running forwards to replace it. The works bleeds off the product.
3. Temperature. The reaction is exothermic, so a low temperature gives a larger $K$ and more ammonia. Here there is a catch from Chapter 12: a low temperature makes the reaction too slow to be useful. The works settles on a warm middle temperature and accepts a smaller $K$ for a workable rate.

The choice of conditions is a trade between how far the reaction goes, set by this chapter, and how fast it goes, set by Chapter 12.
:::

::: check chk:f2-13-add-reactant
A reaction $\mathrm{A} + \mathrm{B} \rightleftharpoons \mathrm{C}$ is at equilibrium. You add more A. Which way does the balance shift, and what happens to the amount of C?
:::

::: check chk:f2-13-pressure
For $2\,\mathrm{SO_2} + \mathrm{O_2} \rightleftharpoons 2\,\mathrm{SO_3}$, all gases, which side has fewer gas molecules? Which way does the balance shift when you raise the pressure?
:::

::: check chk:f2-13-temperature-k
An endothermic reaction is warmed. Does its equilibrium constant rise or fall? Does the balance give more product or less?
:::
