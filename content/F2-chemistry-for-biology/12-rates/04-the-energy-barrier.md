---
title: The energy barrier
---

So far we have measured the rate and described it with a rate law. Now we ask where the rate comes from. Why does a reaction have any speed at all, rather than happening at once or never? And why does a small change in temperature change the speed so much? The answer is a picture of what one reaction event is, built from the idea that matter is made of moving particles.

For two molecules to react, they must first meet. They must collide. This is the first part of the story.

::: definition def:f2-12-collision-theory (Collision theory) {lean="none: a term of chemistry, not a statement of mathematics"}
**Collision theory** explains a reaction as the result of collisions between particles. A reaction happens only when particles collide. Not every collision works: a collision leads to reaction only when the particles hit hard enough and are lined up the right way. Most collisions are too gentle or badly aimed, and the particles bounce apart unchanged.
:::

Collision theory makes the rate law of @sec:the-rate-law plain. The more crowded the reactants, the more often they collide, so the faster the reaction. That is why the rate rises with concentration. In a gas, higher pressure packs the particles closer and speeds the reaction for the same reason.

But collisions by themselves cannot be the whole story. In a glass of peroxide the molecules collide billions of times a second, yet the bottle sits for a year. Almost none of those collisions work. Something holds the reaction back even when the particles are meeting all the time. That something is an energy barrier.

## The barrier

To turn into products, the reactants must pass through an awkward in-between arrangement in which old bonds are half-broken and new ones are only half-made. This arrangement sits higher in energy than either the reactants or the products, so reaching it costs energy. It is a hill the reaction must climb. The reactants are on one side, the products on the other, and in between is a peak. A collision can carry the particles over the peak only if it brings enough energy. The least energy needed is the activation energy.

::: definition def:f2-12-activation-energy (Activation energy) {lean="none: a term of chemistry, not a statement of mathematics"}
The **activation energy** $E_\mathrm{a}$ is the least energy that colliding particles must have for a reaction to happen. It is the height of the energy barrier between the reactants and the products. A high barrier means few collisions have enough energy, so the reaction is slow; a low barrier means many do, so the reaction is fast.
:::

@fig:f2-12-energy-barrier draws the barrier as an energy path. The energy runs up the page, and the horizontal direction follows the reaction from reactants to products. The peak in the middle is the top of the barrier, an arrangement called the [[transition-state>|transition state]], where the bonds are caught half-way. The activation energy is the climb from the reactants up to the peak. The drop from reactants to products is the enthalpy change of Chapter 10, a separate quantity: the barrier sets the speed, the drop sets the direction.

::: figure fig:f2-12-energy-barrier {fig=f2-12-energy-barrier width=0.9 alt="An energy path with energy up the page and the course of the reaction along the page. A level on the left is the reactants. The curve rises to a rounded peak in the middle, marked the transition state, then falls to a lower level on the right, the products. The climb from the reactants up to the peak is marked with an upward arrow as the activation energy E a. The drop from the reactants level down to the products level is marked as the enthalpy change delta H. A note says the barrier sets the speed and the drop sets the direction, and the two are separate."}
The energy path of a reaction. The reactants must climb over a barrier to reach the products. The height of the climb is the activation energy $E_\mathrm{a}$, which sets the rate: a high barrier is a slow reaction. The fall from reactants to products is the enthalpy change $\Delta H$ of Chapter 10, which is about direction, not speed. A reaction can be strongly downhill overall and still have a tall barrier, and so be slow.
:::

## Why warming speeds things up

Now the temperature falls into place. In any sample the particles do not all have the same energy. As Chapter 9 showed for a gas, there is a wide spread: some particles are slow, most are near the middle, and a few are fast. Only the particles at the fast end, with energy above the barrier $E_\mathrm{a}$, can react when they collide. @fig:f2-12-energy-spread shows this spread and marks the barrier.

::: figure fig:f2-12-energy-spread {fig=f2-12-energy-spread width=0.85 alt="A graph of the number of particles against their energy, drawn for two temperatures. Each curve rises from zero, reaches a hump and falls away in a long tail to the right. The warmer curve is lower at its hump and reaches further to the right. A vertical line well to the right marks the activation energy E a. The area under each curve beyond that line is shaded: a small sliver for the cold curve and a clearly larger patch for the warm curve. A note says only particles past E a can react, and warming moves many more particles past it."}
The spread of particle energies at a low and a high temperature. Only particles with energy past the barrier $E_\mathrm{a}$, in the shaded tail, can react. Warming the sample stretches the spread to the right, so the shaded tail grows. A small rise in temperature moves a large share of the particles past the barrier, because the barrier sits far out on the steep edge of the spread.
:::

This is why a small warming gives a large speed-up. The barrier sits far out on the tail of the spread, where the curve is steep, so a little more temperature pushes many more particles past it. Svante Arrhenius put this into one equation in 1889 [@arrhenius1889]. The rate constant grows with temperature as
$$ k = A\,e^{-E_\mathrm{a}/(RT)}, $$
where $T$ is the temperature in kelvin, $R$ is the gas constant and $A$ is a constant for the reaction. The barrier $E_\mathrm{a}$ sits in a negative exponent, so a lower barrier or a higher temperature gives a larger $k$ and a faster reaction [@flowers2019]. For many reactions near room temperature this works out to a handy rule of thumb: the rate roughly doubles for every \qty{10}{°C} of warming [@atkins2016].

::: estimate est:f2-12-milk (Why the cold milk keeps five times longer)
Now answer the milk of @fig:f2-12-opening-plate. The fridge is about \qty{21}{°C} colder than the kitchen. By the rule of thumb, each \qty{10}{°C} of cooling roughly halves the rate, so \qty{21}{°C} of cooling cuts it by a factor of about
$$ 2^{21/10} = 2^{2.1} \approx 4.3. $$
The souring runs about four to five times slower in the fridge, so milk that sours in one day keeps for four or five. This matches the glasses in the opening figure, and it answers the first prediction: a drop of \qty{21}{°C} slows the reaction by a large factor, not a small one.
:::

::: check chk:f2-12-barrier-speed
Reaction P has a high activation energy and reaction Q has a low one, at the same temperature. Which is faster, and why?
:::

::: check chk:f2-12-dh-vs-ea
On an energy path, which part is the activation energy and which is the enthalpy change? Say which of the two sets the speed of the reaction.
:::

::: check chk:f2-12-why-temperature
Use @fig:f2-12-energy-spread to say, in one or two sentences, why a small rise in temperature can give a large rise in rate.
:::
