---
title: Measuring heat
---

Lavoisier caught heat in melting ice. The modern way is gentler and easier: let the heat warm a known mass of water, and measure how much the water warms. From the rise in temperature you can work the heat out. This is the method of the whole chapter, and it has a name.

::: definition def:f2-10-calorimetry (Calorimetry) {lean="none: a term of chemistry, not a statement of mathematics"}
**Calorimetry** is the measuring of a heat by the change in temperature it causes. The apparatus is a calorimeter: a vessel that holds a known mass of water, well shielded from the room, with a thermometer and a stirrer. A reaction is run so that its heat passes into the water, and the heat is read from how much the water warms.
:::

To turn a temperature rise into a heat you need one fact about water: how much energy it takes to warm it. It takes about \qty{4.18}{J} to warm one gram of water by one kelvin [@flowers2019]. This number is the specific heat capacity of water, written $c_p$, and water's is high: water soaks up a great deal of heat for a small rise in temperature. That is why the sea is slow to warm, and why your blood can carry heat around the body. The heat that warms a mass $m$ of water by a temperature change $\Delta T$ is
$$ q = m\,c_p\,\Delta T. $$

Here $q$ is the heat, in joules. The equation is the heart of calorimetry: measure the mass of water and its rise in temperature, and the heat follows. @fig:f2-10-calorimeter shows a simple calorimeter, no more than a cup, a lid, a thermometer and a stirrer.

::: figure fig:f2-10-calorimeter {fig=f2-10-calorimeter width=0.8 alt="A cross-section of a simple coffee-cup calorimeter. An insulated cup holds water, drawn as a shaded region. A lid sits on top. A thermometer dips through the lid into the water, its scale marked. A stirrer also dips in. A label points to the water and reads known mass m. A label on the thermometer reads temperature rise delta T. Below the cup the equation q equals m times c sub p times delta T is written."}
A coffee-cup calorimeter. The insulated cup holds a known mass of water. A thermometer reads its temperature and a stirrer keeps the warmth even. A reaction run in the water passes its heat to the water, and the rise in temperature, put into $q = m\,c_p\,\Delta T$, gives the heat.
:::

Work an example through, to see the size of the numbers.

::: example ex:f2-10-warm-water (The heat that warms a cup of water)
A reaction warms \qty{200}{g} of water by \qty{20}{K}, that is, by 20 degrees. The specific heat capacity of water is $c_p = \qty{4.18}{J/(g K)}$. How much heat did the water take in?

Put the numbers into the equation.
$$ q = m\,c_p\,\Delta T = \qty{200}{g} \times \qty{4.18}{J/(g K)} \times \qty{20}{K} = \qty{1.67e4}{J}. $$
So the water took in about \qty{1.67e4}{J}, which is \qty{16.7}{kJ}. If the reaction gave this heat to the water, then the reaction's heat was $-\qty{16.7}{kJ}$: negative, because the system gave the energy out, as @sec:heat-that-flows set.
:::

A simple coffee-cup calorimeter works well for a reaction run in water, such as dissolving a salt or mixing two solutions. For burning a fuel you need a sturdier instrument, a bomb calorimeter: a sealed steel chamber in which the sample is burned in pure oxygen under pressure, surrounded by a weighed jacket of water. The sealed chamber and the pressurised oxygen make it an instrument for a laboratory, not a kitchen, so in this book the bomb calorimeter stays in the films and the data. For the home, the next section uses a safe open version to burn a peanut, with a flame an adult tends.

::: check chk:f2-10-specific-heat
It takes about \qty{4.18}{J} to warm one gram of water by one kelvin. How much heat warms \qty{500}{g} of water by \qty{10}{K}? Use $q = m\,c_p\,\Delta T$.
:::

::: check chk:f2-10-why-water
Water has a high specific heat capacity. Say what this means, and give one reason it matters for the body.
:::

::: check chk:f2-10-bomb
Why is a bomb calorimeter, and not a coffee-cup calorimeter, used to measure the energy of a food burned in oxygen? Give one reason it belongs in a laboratory, not a kitchen.
:::
