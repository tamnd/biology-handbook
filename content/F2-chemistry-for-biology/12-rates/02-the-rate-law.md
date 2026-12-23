---
title: The rate law
---

In the home lab of @sec:how-fast-a-reaction-goes you watered the peroxide down and the first rate fell. That is the first clue to a general rule: the rate of a reaction depends on how much reactant is there. Put in more and the reaction runs faster; put in less and it runs slower. This makes sense from the picture of a reaction as a crowd of particles that must meet: the more crowded they are, the more often they meet. The exact way the rate depends on the amounts is called the rate law of the reaction.

A [[rate-law>]] is an equation that gives the rate from the concentrations of the reactants. For a reaction with one reactant A, it has the form
$$ \text{rate} = k\,[\mathrm{A}]^n. $$
Two things in this equation are new, and each has a plain meaning. The number $k$ in front is the rate constant, and the power $n$ is the order of the reaction. Take them one at a time.

::: definition def:f2-12-rate-constant (Rate constant) {lean="none: a term of chemistry, not a statement of mathematics"}
The **rate constant** $k$ is the number in the rate law that fixes the speed of a reaction. It is the rate the reaction would have if every concentration in the rate law were \qty{1}{mol/L}. A large $k$ means a fast reaction and a small $k$ a slow one. The rate constant does not change when you change the concentrations, but it does change with temperature, and a catalyst changes it. Its units depend on the order, so that the rate always comes out in mol/(L s).
:::

::: definition def:f2-12-reaction-order (Order of a reaction) {lean="none: a term of chemistry, not a statement of mathematics"}
The **order of a reaction** in a reactant is the power to which that reactant's concentration is raised in the rate law. If $\text{rate} = k\,[\mathrm{A}]^n$, the reaction is of order $n$ in A. The order is found by experiment, not read off the balanced equation. It is often 0, 1 or 2, and it tells you how strongly the rate answers to a change in that concentration.
:::

The order is the useful part, because it tells you at once what doubling a reactant does to the rate. @fig:f2-12-rate-vs-conc draws the three common cases.

::: figure fig:f2-12-rate-vs-conc {fig=f2-12-rate-vs-conc width=0.85 alt="A graph of reaction rate up the page against the concentration of a reactant along the page. Three lines start at the origin region. A flat horizontal line is marked zero order, rate does not change. A straight sloping line through the origin is marked first order, rate doubles when concentration doubles. An upward-bending curve is marked second order, rate goes up fourfold when concentration doubles. Two dotted guide lines show that at twice the concentration the first-order rate is twice as high and the second-order rate is four times as high."}
How the rate answers to the concentration, for the three common orders. Zero order: the rate does not depend on the concentration, so the line is flat. First order: the rate is in proportion to the concentration, so a straight line through the origin, and doubling the concentration doubles the rate. Second order: the rate goes with the square, so doubling the concentration gives four times the rate.
:::

## Read the order from the numbers

You find the order by changing one concentration and watching what the rate does. This is exactly what the diluted peroxide lab does. Change the concentration by a known factor, measure the initial rate each time, and compare.

::: example ex:f2-12-find-order (The order of the peroxide reaction)
In the lab of @sec:how-fast-a-reaction-goes a reader measured the initial rate of the foam at three dilutions of the peroxide, keeping the yeast the same each time. Written as the relative peroxide concentration against the relative first rate:

| Peroxide, relative | Initial rate, relative |
| --- | --- |
| 1 | 1.00 |
| 1/2 | 0.52 |
| 1/4 | 0.26 |

Halve the peroxide and the rate roughly halves; quarter it and the rate falls to about a quarter. The rate follows the concentration in direct proportion, so the reaction is first order in peroxide: $\text{rate} = k\,[\mathrm{H_2O_2}]$. This matches the published kinetics of catalase on dilute peroxide [@flowers2019].
:::

A first-order reaction is the most common and the most useful case, and the rest of this chapter leans on it. In a first-order reaction the rate is the rate constant times the concentration,
$$ \text{rate} = k\,[\mathrm{A}], $$
so the rate is a fixed fraction of what is left. When the concentration is high the reaction is fast; as the concentration falls the reaction slows in step. That steady proportion has a neat result, which is the next section: the time to use up half of what is there is always the same.

::: check chk:f2-12-double
A reaction is second order in its one reactant, $\text{rate} = k\,[\mathrm{A}]^2$. You double the concentration of A. By what factor does the rate change?
:::

::: check chk:f2-12-k-temperature
A student says: "I added more reactant, so the rate constant $k$ went up." Correct the student in one sentence, using the definition of the rate constant.
:::

::: check chk:f2-12-order-from-data
When a reactant's concentration is cut to one third, the initial rate also falls to one third. What is the order of the reaction in that reactant?
:::
