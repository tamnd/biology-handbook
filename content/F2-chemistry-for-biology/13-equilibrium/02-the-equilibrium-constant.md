---
title: The equilibrium constant
---

A reaction reaches the same balanced mixture from either side, as @sec:nothing-seems-to-change showed. So the balance is a fixed property of the reaction, at a given temperature, and we can put a number on it. The number answers a plain question: when the reaction has settled, how much product is there compared with reactant? A reaction that settles with much product has gone a long way. One that settles with little product has barely gone. The equilibrium constant measures that extent.

Two Norwegian chemists, Cato Guldberg and Peter Waage, found the rule in 1864 [@atkins2016]. For a reaction at balance, a certain combination of the concentrations always comes out the same, however much of each substance you start with. Take the general reaction, with the small letters standing for the numbers in the balanced equation of Chapter 8:
$$ a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}. $$
The combination that stays fixed is the product concentrations over the reactant concentrations, each raised to the power of its number in the equation.

::: definition def:f2-13-equilibrium-constant (The equilibrium constant) {lean="none: a term of chemistry, not a statement of mathematics"}
For the balanced reaction $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ at a fixed temperature, the **equilibrium constant** is
$$ K = \frac{[\mathrm{C}]^c\,[\mathrm{D}]^d}{[\mathrm{A}]^a\,[\mathrm{B}]^b}, $$
where each $[\mathrm{X}]$ is the concentration of that substance at equilibrium. The products go on top, the reactants on the bottom, and each number from the balanced equation becomes a power. $K$ depends only on the reaction and the temperature, not on the amounts you start with.
:::

A few rules come with the definition. Each concentration is taken relative to the standard of one [[concentration|mole per litre]], so $K$ is a pure number with no units. A pure solid or a pure liquid, such as the water in which a reaction runs, is left out of the expression, because its amount does not change as the reaction goes. For a reaction between gases you may use the [[partial-pressure|partial pressures]] of Chapter 9 in place of the concentrations, which gives a constant written $K_p$. The idea is the same in every case: a fixed ratio of products to reactants at balance.

## What the value tells you

The size of $K$ tells you at a glance how far the reaction goes.

- A large $K$, far above 1, means the top of the fraction is large: at balance there is much product and little reactant. The reaction goes nearly to the end.
- A small $K$, far below 1, means the bottom is large: at balance there is much reactant and little product. The reaction barely goes.
- A $K$ near 1 means reactant and product are present in like amounts at balance.

So one number sorts reactions into those that run almost to completion, those that barely stir, and those that settle halfway. @sec:equilibrium-across-scales sets a row of these constants side by side, from the splitting of water, with a tiny $K$, to reactions that run all the way.

## Finding K from a measured mixture

You find $K$ by letting a reaction settle and measuring what is there. Work one case through.

::: example ex:f2-13-hi (The equilibrium constant for hydrogen iodide)
Hydrogen and iodine, both gases, combine to hydrogen iodide: $\mathrm{H_2} + \mathrm{I_2} \rightleftharpoons 2\,\mathrm{HI}$. A sealed flask is left until it settles. The concentrations at balance are measured as $[\mathrm{H_2}] = \qty{0.020}{mol/L}$, $[\mathrm{I_2}] = \qty{0.020}{mol/L}$ and $[\mathrm{HI}] = \qty{0.14}{mol/L}$ [@atkins2016]. The balanced equation has a 2 in front of HI, so the concentration of HI is squared, and H2 and I2 each carry the power 1:
$$ K = \frac{[\mathrm{HI}]^2}{[\mathrm{H_2}]\,[\mathrm{I_2}]} = \frac{(0.14)^2}{0.020 \times 0.020} = \frac{0.0196}{0.00040} \approx 49. $$
So $K \approx 49$ for this reaction at the temperature of the flask. The value is well above 1, so at balance there is far more hydrogen iodide than hydrogen or iodine. The reaction goes most of the way, but not the whole way: some hydrogen and iodine always remain.
:::

The same flask, started with pure hydrogen iodide instead, would settle at the same value of $K$. That is the point of a constant: it is a fixed property of the reaction. You may begin with any amounts you like, but when the mixture settles, this one combination of the concentrations always comes out at about 49.

::: check chk:f2-13-write-k
Write the equilibrium constant for the reaction $\mathrm{N_2} + 3\,\mathrm{H_2} \rightleftharpoons 2\,\mathrm{NH_3}$, with each concentration raised to the right power.
:::

::: check chk:f2-13-large-small
Reaction P has $K = 1 \times 10^{6}$ and reaction Q has $K = 1 \times 10^{-6}$. For each, say whether the balanced mixture holds mostly reactant or mostly product.
:::

::: check chk:f2-13-compute-k
A reaction $\mathrm{A} \rightleftharpoons \mathrm{B}$ settles with $[\mathrm{A}] = \qty{0.10}{mol/L}$ and $[\mathrm{B}] = \qty{0.40}{mol/L}$. Find $K$, and say which side the balance favours.
:::
