---
title: Distance from equilibrium pays
---

Put some ATP into a bottle of salt water with an enzyme that lets it react with water, close the bottle, and come back in a year. The reaction has come to rest. For one molecule of ATP that is left there are tens of millions of ADP. Nothing in this bottle can do work, although it holds the same kinds of molecules as a living cell.

A red blood cell holds nine molecules of ATP for each one of ADP. The molecules are the same. The *mixture* is not, and the mixture is what pays.

## The standard value is a value for one mixture

The free energy change of a reaction depends on how much there is of each substance. Volume F2 gave the law. In words: take the value for a standard mixture, and add a correction for the mixture that you have.

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \Delta G = \Delta G'^{\circ} + RT \ln Q, \qquad Q = \frac{[\mathrm{ADP}]\,[\mathrm{P_i}]}{[\mathrm{ATP}]}. $$ {#eq:m2-02-price}

$Q$ is the [[reaction-quotient]], with each concentration in moles per litre. Water does not appear in it, because its concentration hardly changes. $\Delta G'^{\circ}$ is the *biochemical standard value*, read "delta G nought prime". It is the free energy change when each substance is at one mole per litre, at pH 7 and \qty{25}{°C}. The small dash says pH 7, and tells you that the proton is not in $Q$.

For the splitting of ATP the standard value is \qty{-30.5}{kJ/mol} [@nelson2021]. Values from \qty{-26}{kJ/mol} to \qty{-32}{kJ/mol} are in print, for different amounts of magnesium and salt, so do not trust the last digit.

One mole per litre is a syrup. No cell comes near it: it has millimoles of all three. In the standard mixture $Q$ is 1. In a cell it is a few thousandths or less. The correction is the logarithm of a small number, so it is negative, and it makes the pay larger.

## Q against K

There is a second way to write the same law, and it shows what is going on. At rest $\Delta G$ is zero and $Q$ has the value of the equilibrium constant $K'$, again for pH 7. Put that into @eq:m2-02-price: $0 = \Delta G'^{\circ} + RT \ln K'$. So the standard value *is* the equilibrium constant, written as an energy:

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \Delta G'^{\circ} = -RT \ln K', \qquad \Delta G = RT \ln \frac{Q}{K'}. $$ {#eq:m2-02-distance}

The free energy change says how far the mixture is from rest, counted in factors.

::: proposition prop:m2-02-distance-pays (Distance pays)
Let $T$, $Q$ and $K$ be greater than zero, and let $\Delta G = RT \ln(Q/K)$. Then $\Delta G$ is below zero exactly when $Q < K$, and it is zero exactly when $Q = K$. Each time $Q/K$ becomes ten times smaller, $\Delta G$ falls by the same amount, $RT \ln 10$.
:::

::: proof
$R$ and $T$ are greater than zero, so $\Delta G$ has the sign of $\ln(Q/K)$. The logarithm of a positive number $x$ is below zero exactly when $x < 1$, and it is zero exactly when $x = 1$. Here $x = Q/K$, and because $K > 0$, $Q/K < 1$ says the same as $Q < K$, and $Q/K = 1$ the same as $Q = K$.

For the last part, put $Q/K$ divided by ten into the formula. Since $\ln(x/10) = \ln x - \ln 10$, the new value is $RT \ln(Q/K) - RT \ln 10$.
:::

This is a statement about a formula. Whether a cell has the concentrations that you put in, no proof can tell. For that we need the next section.

How large is the step? At \qty{37}{°C}, $RT$ is \qty{2.58}{kJ/mol} and $RT \ln 10$ is \qty{5.94}{kJ/mol}. So each factor of ten between a cell and its rest is worth about 6 kilojoules for each mole. @fig:m2-02-distance shows the straight line that comes out of this.

::: figure fig:m2-02-distance {fig=m2-02-distance width=1 alt="A chart. Along the bottom the ratio Q over K in powers of ten, from 1 at the left to ten to the minus 11 at the right. A straight line falls from 0 at the left to about minus 65 kilojoules per mole at the right. Four marks lie on it: rest at 0, the standard mixture near minus 30, the red cell near minus 53, and the resting calf muscle near minus 61. A small bracket shows one factor of ten, 6 kilojoules."}
The free energy of ATP splitting against the distance from equilibrium, at \qty{37}{°C}. At the left the reaction is at rest. Each step to the right makes $Q/K$ ten times smaller and adds the same 5.9 kilojoules. The two cells are worked in the next section.
:::

The standard mixture is one point among many on this line. Nothing in nature stands there. Chemists agreed on it, so that they can compare tables.

## A red cell, worked

::: example ex:m2-02-red-cell (The pay in a human red cell)
A human red blood cell holds \qty{2.25}{mmol/L} of ATP, \qty{0.25}{mmol/L} of ADP and \qty{1.65}{mmol/L} of phosphate (BNID 100870, 100873 and 100872) [@milo2010; @nelson2021]. Its temperature is \qty{37}{°C}, so $T = \qty{310.15}{K}$.

*Step 1. The quotient, in moles per litre.* $Q = 0.00025 \times 0.00165/0.00225 = 0.000183$.

*Step 2. The correction.* $RT \ln Q = \qty{2.58}{kJ/mol} \times (-8.60) = \qty{-22.2}{kJ/mol}$.

*Step 3. Add the standard value.* $\Delta G = \qty{-30.5}{kJ/mol} - \qty{22.2}{kJ/mol} = \qty{-52.7}{kJ/mol}$.

*Step 4. The distance.* With $K' = 1.4 \times 10^{5}$, the ratio $Q/K'$ is about $1.3 \times 10^{-9}$. The mixture is nearly a billion times away from rest.
:::

One warning belongs to step 3. The standard value was measured for 25 degrees and we used it at 37. The shift is small, less than half a kilojoule, and an exercise lets you work it out.

So the cell gets 53 kilojoules for a mole of ATP and not 30. The extra 22 do not come from the molecule. Somebody has to keep the mixture away from rest: enzymes that take ADP and phosphate and make ATP again, all the time, with energy from food. When they stop, the mixture slides to rest, and the ATP that is left is worth less and less, until it is worth nothing.

Think of a mountain lake above a power station. Its water pays because it lies high, and it lies high because rain keeps bringing it up. A cell is the lake and the rain in one.

::: check chk:m2-02-standard-mixture
What is $\Delta G$ in a mixture with one mole per litre of ATP, of ADP and of phosphate, at pH 7 and \qty{25}{°C}? What is $Q$?
:::

::: check chk:m2-02-ten-times
In a muscle that works hard, $Q$ becomes a hundred times larger than at rest. By how many kilojoules per mole does the pay change, and in which direction? Take \qty{37}{°C}.
:::
