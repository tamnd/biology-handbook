---
title: What a catalyst does
---

The barrier of @sec:the-energy-barrier is fixed for a given reaction, so there seem to be only two ways to speed a reaction up: add more reactant, or warm it. But there is a third way, and it is the one a cell uses. You can lower the barrier itself. A substance that does this, without being used up, is a catalyst.

::: definition def:f2-12-catalyst (Catalyst) {lean="none: a term of chemistry, not a statement of mathematics"}
A **catalyst** is a substance that speeds up a reaction without being used up by it. It works by giving the reaction a new path with a lower activation energy. Because it is not used up, a small amount of catalyst can help a large amount of reactant react, over and over. A catalyst is there at the end of the reaction in the same amount as at the start.
:::

A catalyst does not push the reaction harder. It opens an easier way round the barrier. The uncatalysed reaction must climb the full barrier of @fig:f2-12-energy-barrier. The catalyst binds the reactants, holds them in a helpful arrangement and offers a different route to the products, one whose highest point is lower. @fig:f2-12-catalyst-path draws both paths on one diagram.

::: figure fig:f2-12-catalyst-path {fig=f2-12-catalyst-path width=0.95 alt="An energy path diagram with two routes from the same reactants on the left to the same products on the right. The upper route is a single tall hill, marked without a catalyst, with a tall upward arrow for its large activation energy. The lower route is a smaller hill, marked with a catalyst, with a short upward arrow for its small activation energy; it is drawn as a gentle double bump to suggest the catalyst holds the reactants partway. Both routes start at the same reactants level and end at the same products level, and a note marks that the start and end, and so the enthalpy change, are the same for both."}
The same reaction with and without a catalyst. Both routes begin at the same reactants and end at the same products, so the enthalpy change is the same either way. The catalyst does not change where the reaction starts or ends. It only lowers the barrier in between, from the tall hill to the short one, so that far more collisions have enough energy. The reaction runs faster, but to the same destination.
:::

Three things follow from the diagram, and each one matters.

First, a catalyst changes the rate, not the direction. The reactants and products sit at the same heights with or without it, so the enthalpy change is unchanged, and a catalyst cannot make a reaction go that would not go on its own. It only speeds up one that was already downhill in free energy.

Second, a catalyst speeds up the forward and the back reaction by the same factor, because it lowers the one barrier that both must cross. So it does not shift the balance of a reaction that can go both ways. It only brings the system to that balance sooner. The balance itself, the [[chemical-equilibrium>]], is the subject of the next chapter.

Third, because the barrier is in a negative exponent in the Arrhenius equation, even a modest lowering gives a large speed-up. @est:f2-12-catalyst-speedup works out how large.

::: estimate est:f2-12-catalyst-speedup (How much a lower barrier helps)
A catalyst lowers the activation energy of a reaction by \qty{30}{kJ/mol} at body temperature, $T = \qty{310}{K}$. By the Arrhenius equation the rate constant changes by the factor
$$ e^{\Delta E_\mathrm{a}/(RT)} = e^{30000/(8.314 \times 310)} \approx e^{11.6} \approx 1 \times 10^{5}. $$
So lowering the barrier by \qty{30}{kJ/mol}, less than half the strength of a single bond, speeds the reaction up by about a hundred thousand times [@flowers2019]. This is why a small drop in the barrier is worth so much, and why living things invest so heavily in catalysts.
:::

Catalysts are everywhere in industry and in daily life. A thin layer of platinum and other metals in a car's exhaust, the catalytic converter, turns poisonous gases into safer ones as they rush past, and comes out unchanged. Iron catalyses the reaction that fixes nitrogen from the air into fertiliser. The metals do not appear in the balanced equation, because they are recovered at the end. But the finest catalysts of all are not metals. They are the enzymes a cell builds from protein, and they are the next section.

::: check chk:f2-12-not-used-up
A pinch of catalyst helps many kilograms of reactant react. How can so little do so much? Answer in one sentence.
:::

::: check chk:f2-12-same-ends
Does a catalyst change the enthalpy change $\Delta H$ of a reaction? Use @fig:f2-12-catalyst-path to say why or why not.
:::

::: check chk:f2-12-direction
A reaction is uphill in free energy and does not go. A friend says: "Add a catalyst and it will go." Is the friend right? Say why.
:::
