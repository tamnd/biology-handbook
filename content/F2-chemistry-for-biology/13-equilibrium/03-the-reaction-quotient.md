---
title: The reaction quotient
---

The equilibrium constant describes a reaction that has already settled. But often you hold a mixture that has not settled, and you want to know which way it will go: forwards to more product, or backwards to more reactant. For that you need a number you can work out at any moment, not only at balance. It is the reaction quotient, and it is built from the same fraction as the equilibrium constant.

::: definition def:f2-13-reaction-quotient (The reaction quotient) {lean="none: a term of chemistry, not a statement of mathematics"}
The **reaction quotient** $Q$ has the same form as the equilibrium constant, with the products over the reactants and each concentration raised to its number in the balanced equation. The difference is that $Q$ uses the concentrations at the moment you look, whether or not the reaction has settled:
$$ Q = \frac{[\mathrm{C}]^c\,[\mathrm{D}]^d}{[\mathrm{A}]^a\,[\mathrm{B}]^b} \quad\text{at any moment.} $$
At equilibrium, and only then, $Q$ equals $K$.
:::

So $Q$ is a snapshot and $K$ is the fixed target. Compare the two and you know the next move. The reaction always runs in the direction that brings $Q$ towards $K$.

- If $Q < K$, there is too little product. The reaction runs forwards, making more product, until $Q$ rises to $K$.
- If $Q > K$, there is too much product. The reaction runs backwards, making more reactant, until $Q$ falls to $K$.
- If $Q = K$, the mixture is already at equilibrium and does not move.

@fig:f2-13-reaction-quotient draws this as a number line with $K$ fixed and $Q$ sliding towards it.

::: figure fig:f2-13-reaction-quotient {fig=f2-13-reaction-quotient width=0.85 alt="A horizontal number line for the reaction quotient Q, low on the left and high on the right. A fixed mark part way along is labelled K, the target. A point to the left of K is labelled Q less than K, with an arrow pointing right towards K and a note the reaction runs forwards. A point to the right of K is labelled Q greater than K, with an arrow pointing left towards K and a note the reaction runs backwards. At K itself a small label reads at equilibrium."}
The reaction quotient and the target. $K$ is fixed by the reaction and the temperature. $Q$ is where the mixture stands now. If $Q$ sits to the left of $K$, the reaction runs forwards and $Q$ rises to meet $K$. If $Q$ sits to the right, the reaction runs backwards and $Q$ falls to meet $K$. Either way the mixture moves until $Q = K$.
:::

::: example ex:f2-13-quotient (Which way will the mixture go?)
For $\mathrm{H_2} + \mathrm{I_2} \rightleftharpoons 2\,\mathrm{HI}$ the equilibrium constant is $K \approx 49$, from @sec:the-equilibrium-constant. You mix the three gases so that $[\mathrm{H_2}] = \qty{0.10}{mol/L}$, $[\mathrm{I_2}] = \qty{0.10}{mol/L}$ and $[\mathrm{HI}] = \qty{0.10}{mol/L}$. Which way will the reaction run? Work out $Q$ with these concentrations:
$$ Q = \frac{[\mathrm{HI}]^2}{[\mathrm{H_2}]\,[\mathrm{I_2}]} = \frac{(0.10)^2}{0.10 \times 0.10} = 1.0. $$
Now $Q = 1.0$, which is well below $K = 49$. So $Q < K$: there is too little hydrogen iodide. The reaction runs forwards, making more hydrogen iodide and using up hydrogen and iodine, until $Q$ climbs from 1 to 49. Without computing anything else, you know the direction.
:::

## The balance point is the lowest free energy

The reaction quotient is the bridge from this chapter back to Chapter 11 and the [[gibbs-free-energy>]]. Chapter 11 said that a reaction runs in the direction that lowers the free energy, and stops where the free energy is lowest. The quotient $Q$ tells you where on that slope the mixture stands. The free energy change of the reaction at any moment is
$$ \Delta G = \Delta G^\circ + RT \ln Q, $$
where $\Delta G^\circ$ is the free energy change under standard conditions, $R$ is the gas constant and $T$ is the temperature [@atkins2016]. When $Q$ is small, the logarithm is negative, $\Delta G$ is negative, and the reaction runs forwards. As the reaction proceeds, $Q$ rises and $\Delta G$ climbs towards zero.

At equilibrium the free energy is at its lowest, so it is changing neither up nor down: $\Delta G = 0$. Put that into the equation, with $Q = K$ at balance, and you get a clean tie between the two chapters:
$$ 0 = \Delta G^\circ + RT \ln K, \quad\text{so}\quad \Delta G^\circ = -RT \ln K. $$
A reaction with a large negative standard free energy change has a large $K$ and goes nearly to the end. A reaction with a positive standard free energy change has a small $K$ and barely goes. The equilibrium constant of this chapter and the free energy of Chapter 11 are two readings of one thing: how far downhill the reaction can run before it reaches the bottom.

::: check chk:f2-13-q-vs-k
A reaction has $K = 10$. At some moment its reaction quotient is $Q = 200$. Which way will the reaction run, and what happens to $Q$ as it does?
:::

::: check chk:f2-13-q-equals-k
At a certain moment $Q = K$ for a reaction. What is happening in the mixture, and will the concentrations change?
:::

::: check chk:f2-13-free-energy
A reaction has a large negative standard free energy change $\Delta G^\circ$. Using $\Delta G^\circ = -RT \ln K$, say whether its equilibrium constant is large or small, and whether the reaction goes nearly to the end or barely goes.
:::
