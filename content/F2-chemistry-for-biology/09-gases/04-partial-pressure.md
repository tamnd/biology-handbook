---
title: Partial pressure
---

Air is not one gas but a mixture. By count of molecules, dry air is about 78 parts nitrogen, 21 parts oxygen and one part argon and other gases in every hundred [@flowers2019]. The molecules fly about together, mixed through and through, each kind on its own paths. A wall feels the strikes of all of them at once, and the total pressure is the sum of all those strikes. But only the oxygen keeps a cell alive. To follow the oxygen you must split the total pressure into the share that each gas carries.

John Dalton, around 1801, saw how to do it. Each gas in a mixture behaves as if the others were not there. Its molecules fly and strike the walls on their own, and press with a pressure of their own, as if that gas by itself filled the whole space. This share is the partial pressure of that gas. The strikes of all the gases add up, so the partial pressures add up to the total.

::: definition def:f2-09-partial-pressure (Partial pressure) {lean="none: a term of chemistry, not a statement of mathematics"}
The **partial pressure** of a gas in a mixture is the pressure that gas by itself would have if it filled the whole volume at the same temperature. Each gas presses as if the others were not there, so the partial pressures of all the gases add up to the total pressure. This last statement is Dalton's law. The partial pressure of one gas is its share of the molecules times the total pressure:
$$ p_{\mathrm{O}_2} = x_{\mathrm{O}_2}\, p, $$ {#eq:f2-09-partial}
where $x_{\mathrm{O}_2}$ is the share of the molecules that are oxygen and $p$ is the total pressure.
:::

The share $x_{\mathrm{O}_2}$ is a pure number between 0 and 1. For oxygen in dry air it is about 0.21. @fig:f2-09-partial-pressure shows a box of mixed gas with its partial pressures, at sea level and on the summit of Everest. The share of oxygen is the same in both. The total pressure is not, and that is what changes the partial pressure of oxygen.

::: figure fig:f2-09-partial-pressure {fig=f2-09-partial-pressure width=0.95 alt="Two boxes of gas side by side. Each holds two kinds of dot, dark for nitrogen and light for oxygen, in the same ratio of about four to one. The left box, marked sea level, is packed with dots and shows a total pressure of about 100 kilopascals, split into about 79 kilopascals of nitrogen and about 21 kilopascals of oxygen. The right box, marked Everest summit, holds the same ratio of dots but far fewer of them, and shows a total pressure of about 34 kilopascals, split into about 27 kilopascals of nitrogen and about 7 kilopascals of oxygen. A bar under each box breaks the total pressure into the two partial pressures."}
Partial pressure at two heights. In both boxes about one dot in five is oxygen, the light ones. At sea level (left) the box is full, so the oxygen carries about a fifth of a large total. On the summit (right) the same share of a small total gives a much smaller oxygen partial pressure, about a third of the sea-level one.
:::

Now the first Predict question can be answered.

::: example ex:f2-09-po2 (The partial pressure of oxygen, sea and summit)
Oxygen is about a share $x_{\mathrm{O}_2} = \qty{0.209}{}$ of dry air at every height. At the sea the total pressure is $p = \const{atm}$, so from @eq:f2-09-partial
$$ p_{\mathrm{O}_2} = x_{\mathrm{O}_2}\, p = \qty{21}{kPa}. $$
On the summit of Everest the total pressure is only about \qty{34}{kPa}, so with the same share
$$ p_{\mathrm{O}_2} = 0.209 \times \qty{34}{kPa} = \qty{7.1}{kPa}. $$
The share of oxygen has not changed, but its partial pressure has fallen to about a third. It is the partial pressure, not the share, that drives oxygen into the blood.
:::

So the friend in the Predict question was wrong. A breath on the summit is the same fifth-oxygen air as at the sea, but the oxygen in it presses at only about \qty{7}{kPa} against about \qty{21}{kPa} at the sea. The share is a red herring. The quantity that matters for the body is the partial pressure of oxygen, and that falls with the total pressure as you climb. The next sections show why the partial pressure, and not the share, is what pushes oxygen into a liquid and onto the carrier in the blood.

::: check chk:f2-09-share-vs-partial
Two climbers argue. One says the air on Everest holds less oxygen; the other says it holds the same fifth of oxygen as at the sea. In what sense is each one right? Use the words share and partial pressure.
:::

::: check chk:f2-09-dalton-add
A tank holds nitrogen at a partial pressure of \qty{60}{kPa} and oxygen at a partial pressure of \qty{40}{kPa}, and nothing else. What is the total pressure in the tank, and what share of the molecules are oxygen?
:::
