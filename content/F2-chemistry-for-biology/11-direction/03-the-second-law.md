---
title: The second law
---

A change runs towards the state it can reach in the most ways. But a reaction is never on its own. It sits in a flask, and the flask sits in a room, and the heat it gives out or takes in changes the room as well. To judge the direction you must count the arrangements of both: the system and its surroundings together. The rule that governs the sum is the second law of thermodynamics, stated by Rudolf Clausius, who named entropy in 1865 [@clausius1865].

::: definition def:f2-11-second-law (The second law of thermodynamics) {lean="none: a law of physics, stated here in words"}
The **second law of thermodynamics** says that in any spontaneous change the total entropy of the system and its surroundings increases:
$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{system} + \Delta S_\mathrm{surroundings} > 0. $$
The total never falls on its own. A change runs by itself only in the direction that raises the total entropy. At best, for a change poised to go neither way, the total stays the same. Clausius put it in one line: the entropy of the world tends to a maximum.
:::

The second law explains the oldest one-way street of all, heat flowing from hot to cold. Move a small packet of energy from a hot body to a cold one. The hot body loses a little entropy and the cold body gains a little, but the two amounts do not match. The same energy buys more arrangements in the cold body than it costs in the hot one, so the total entropy rises. Heat flows from hot to cold because that is the direction that raises the total count. Push heat the other way, from cold to hot, and the total would fall, which the second law forbids without outside help. A refrigerator can do it, but only by giving out more entropy elsewhere, through the work its motor spends.

## The surroundings keep the books

A reaction changes the entropy of its surroundings in one plain way: by the heat it passes to them. At constant pressure that heat is the enthalpy change of @sec:enthalpy. An exothermic reaction, with a negative $\Delta H$, pours heat into the surroundings and raises their entropy. An endothermic reaction draws heat out of the surroundings and lowers it. The size depends on the temperature, because the same heat buys more arrangements in cold surroundings than in warm ones. The entropy change of the surroundings is

$$ \Delta S_\mathrm{surroundings} = -\frac{\Delta H}{T}, $$

where $T$ is the temperature in kelvin [@atkins2016]. The minus sign carries the bookkeeping of @sec:heat-that-flows. When the reaction gives heat out, $\Delta H$ is negative, so $\Delta S_\mathrm{surroundings}$ is positive: the surroundings gain entropy. @fig:f2-11-second-law draws the two entropy changes and their sum.

::: figure fig:f2-11-second-law {fig=f2-11-second-law width=0.9 alt="A large box marked surroundings holds a smaller box marked system. Wavy heat arrows cross from the system into the surroundings, marked heat, minus delta H. On the system box a label reads change in system entropy, delta S system, which may be plus or minus. On the surroundings box a label reads change in surroundings entropy equals minus delta H over T. At the bottom a wide upward arrow is marked the total, delta S system plus delta S surroundings, must be greater than zero for a spontaneous change."}
A reaction and its surroundings. The heat the reaction gives out, $-\Delta H$, raises the entropy of the surroundings by $-\Delta H / T$. The system has its own entropy change, up or down. The second law weighs the two together: the change runs by itself only if the sum, the total entropy change, is positive.
:::

Now Berthelot's near miss makes sense. An exothermic reaction gives heat to the surroundings and raises their entropy, which pushes the total up. That is why so many spontaneous reactions give out heat: the heat is doing real work, on the surroundings' side of the ledger. But it is only one side. The system has its own entropy change too. When the system's entropy rises enough, a reaction can run even while it takes heat in and lowers the surroundings' entropy.

The cold pack is the case in point. Its salt dissolves and takes heat in, so $\Delta H$ is positive and the surroundings lose entropy. Yet the solid salt, packed in a tidy crystal, breaks into ions that spread through the water, and that spreading raises the system's entropy by more than the surroundings lose. The total rises, so the salt dissolves on its own. The spreading dye is the same story with the heat left out: no heat moves, the surroundings do not change, and the system's own rise in entropy carries the whole total. Heat was never the only driver. It was one entry in a larger account.

Keeping two separate entropy changes, one for the system and one for the surroundings, is awkward. The next section folds them into a single quantity for the system by itself, so that one number decides the direction.

::: check chk:f2-11-hot-cold
Heat flows from a hot body to a cold one, never the reverse. Explain, using the second law and the idea of arrangements, why this direction raises the total entropy.
:::

::: check chk:f2-11-surroundings
A reaction gives out \qty{120}{kJ} of heat to its surroundings at \qty{300}{K}. Find the entropy change of the surroundings, using $\Delta S_\mathrm{surroundings} = -\Delta H / T$. Is it positive or negative?
:::

::: check chk:f2-11-cold-pack-entropy
A cold pack dissolves its salt while taking heat in, so the surroundings lose entropy. Explain how the change can still be spontaneous, in terms of the total entropy.
:::
