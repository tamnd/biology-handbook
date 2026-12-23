---
title: The air as a column
---

Stand at the sea and a tall column of air rises above you, all the way to space. The air has weight. The whole column presses down on you, and that weight, spread over each square metre, is the pressure at the sea, about \const{atm}. Climb a mountain and part of the column is now below you. Less air lies above, so it weighs less, and the pressure falls. This is why a sealed bag puffs up on a mountain and why your ears pop in a fast lift. The pressure of the air is the weight of the air above, and that grows less as you climb.

The fall is not steady. The air near the ground is squeezed by all the air above it, so it is dense, and a short climb sheds much of it. Higher up the air is already thin, so the same climb sheds less. @fig:f2-09-air-column shows the column against the side of a mountain, from the sea to the summit of Everest. The pressure halves for about every \qty{5.5}{km} you rise. It falls by the same factor for each equal step up, which is the mark of an exponential fall.

::: figure fig:f2-09-air-column {fig=f2-09-air-column width=0.75 alt="A tall vertical column drawn beside a height scale in kilometres, from 0 at the sea to about 9 at the top. The column is packed with dots at the bottom and thins steadily towards the top. Four heights are marked with the air pressure and the share of oxygen. At the sea, about 100 kilopascals and one fifth oxygen. At 3 kilometres, about 70 kilopascals and one fifth oxygen. At 5.5 kilometres, about 50 kilopascals, half the sea value, and one fifth oxygen. At 8.8 kilometres, the summit of Everest, about 34 kilopascals, a third of the sea value, and still one fifth oxygen. A small note points out that the share of oxygen is the same at every height, but the number of molecules in each breath falls with the pressure."}
The air as a column that thins with height. The pressure at each height is the weight of all the air above it. It falls fast low down, where the air is dense, and slower high up, where the air is already thin. The share of oxygen stays about one fifth all the way up. What changes is the total: the summit air holds about a third as many molecules in each breath as the sea air.
:::

You can estimate the pressure on a high mountain without climbing it.

::: estimate est:f2-09-everest (The pressure on the summit of Everest)
The pressure falls by a fixed factor for each equal step up, so $p = p_0\, e^{-h/H}$, where $p_0$ is the sea-level pressure, $h$ the height and $H$ a scale height. The scale height is the rise over which the pressure drops to about a third, and for cold air $H = \qty{7.6}{km}$. For the summit of Everest, $h = \qty{8.8}{km}$, with $p_0 = \const{atm}$,
$$ p = p_0\, e^{-h/H} \approx \qty{32}{kPa}. $$
The barometer carried to the summit in 1981 read about \qty{34}{kPa}, close to one third of the sea-level value [@west1983]. The simple estimate is close, and it is a little low because the air is not all at one temperature.
:::

The point that matters for life is in the figure. The share of oxygen does not change with height. Dry air is about one fifth oxygen at the sea, at 3 kilometres, and on the summit of Everest alike. Winds mix the air so well that the shares of its gases stay almost fixed up to far above any mountain. So the thin air does not lack oxygen in the sense of a wrong mixture. It is the right mixture, with too few molecules of everything, oxygen included. A breath on the summit draws in the same fifth-oxygen air, but a third as much of it. The body must work with a third as many oxygen molecules in each breath.

This is why the question of the chapter is sharp. The climber is not breathing bad air. The climber is breathing good air, thinned. To see exactly how the thinning starves the blood, you need the share of the pressure that oxygen by itself carries. That is the next section.

::: check chk:f2-09-why-pressure-falls
A climber reads a lower air pressure at the top of a mountain than at the bottom. Using the idea of the air as a column with weight, explain why the pressure is lower at the top.
:::

::: check chk:f2-09-halving
The pressure of the air halves for about every \qty{5.5}{km} of height. The summit of Everest is close to \qty{8.8}{km}. Without a calculator, is the pressure there more or less than half the sea-level value, and roughly what fraction of it? Say how you reached your answer.
:::
