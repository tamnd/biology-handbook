---
title: The gas laws
---

Put a blown-up balloon in a freezer and it shrinks. Take it out and it swells back. Carry a sealed bag of crisps up a mountain and it puffs up tight. Let a bubble go at the bottom of a swimming pool and it grows as it rises. In each case a fixed amount of gas changes its volume, and each change follows one simple rule. Three measurements settle a gas: its pressure, its volume and its temperature. Fix the amount of gas, and these three are tied together.

Robert Boyle measured the first tie in 1662. He trapped air in the closed end of a bent glass tube and poured mercury into the open end to press on it. The more he pressed, the smaller the trapped air became. He found that the pressure times the volume stayed the same: double the pressure and the volume halves [@flowers2019]. A century later Jacques Charles and Joseph Gay-Lussac measured the tie to temperature: heat a fixed amount of gas at a fixed pressure and its volume grows in step with its temperature in kelvin. Amedeo Avogadro added the last piece: equal volumes of any gas, at the same pressure and temperature, hold the same number of molecules.

::: experiment xp:f2-09-boyle (Boyle presses on trapped air)
In 1662 Robert Boyle trapped a pocket of air in the short, closed arm of a J-shaped glass tube. He poured mercury into the long, open arm, so the weight of the mercury pressed on the trapped air. As he added mercury, the trapped air shrank. He read the length of the air pocket and the difference in the mercury levels, which gave the pressure. The pressure times the volume of the air stayed near one value through the whole run [@flowers2019].
:::

These three ties join into one law. It holds exactly for an imagined gas whose molecules take no space and do not pull on each other, and closely for real air away from extreme pressure or low temperature.

::: law law:f2-09-ideal-gas (The ideal gas law) {evidence=xp:f2-09-boyle lean="none: an empirical law of chemistry; the evidence is Boyle's measurement"}
The **ideal gas law** ties the pressure $p$, the volume $V$, the amount $n$ in [[mole>|moles]] and the temperature $T$ of a gas in one equation:
$$ pV = nRT, $$ {#eq:f2-09-ideal-gas}
where $R$ is the molar gas constant, the same for every gas. The temperature is in kelvin. The law fails at extreme pressure, where the molecules are no longer far apart, and near the temperature where the gas turns to liquid.
:::

The gas constant $R$ carries the units that make the two sides agree. Its value is $R = \const{R}$. With the pressure in pascals, the volume in cubic metres and the temperature in kelvin, @eq:f2-09-ideal-gas gives the amount in moles. @fig:f2-09-gas-laws shows the three ties that the one law holds together.

::: figure fig:f2-09-gas-laws {fig=f2-09-gas-laws width=0.95 alt="Three small panels showing the ties inside the ideal gas law. The first, pressure against volume at fixed temperature, a curve that falls: double the pressure and the volume halves. The second, volume against temperature in kelvin at fixed pressure, a straight line through the origin. The third, two boxes of equal size at the same pressure and temperature, each holding the same number of dots though the dots are of different kinds. Each panel is labelled with the quantity held fixed."}
The three ties inside the one law. Left: at fixed temperature, pressure times volume is constant, so the curve falls (Boyle). Middle: at fixed pressure, volume rises in step with temperature in kelvin (Charles). Right: equal volumes at the same pressure and temperature hold equal numbers of molecules (Avogadro).
:::

The law lets you find any one of the four quantities from the other three. A common use is to find the volume that one mole of gas fills.

::: example ex:f2-09-molar-volume (The volume of one mole of gas at body heat)
One mole of any gas fills about the same volume at a given pressure and temperature. From @eq:f2-09-ideal-gas, $V = nRT/p$. Take one mole of gas at body temperature and sea-level pressure, so $n = \qty{1}{mol}$, $T = \qty{310}{K}$ and $p = \const{atm}$. Then
$$ V = \frac{nRT}{p} = \qty{0.0254}{m^3} \approx \qty{25}{L}. $$
A mole of gas at body heat fills about 25 litres, the size of a small bucket, whatever the gas. This is why a gas, so light, still takes up so much room: its molecules are far apart.
:::

Notice what the law does not contain: the kind of gas. One mole of oxygen and one mole of nitrogen fill the same volume under the same conditions, because the law counts molecules, not their mass or their size. A heavy gas weighs more in the same volume, but it presses on the walls as hard, because pressure comes from how often and how fast the molecules strike, not from their mass on its own. This is what lets the next sections treat a breath of air as one gas, and then split it into its parts.

::: check chk:f2-09-balloon-freezer
A tied balloon shrinks when you put it in the freezer and swells when you warm it, with no air let in or out. Use @eq:f2-09-ideal-gas, at fixed pressure and amount, to explain the change in volume.
:::

::: check chk:f2-09-same-volume
One mole of oxygen and one mole of carbon dioxide are held at the same temperature and pressure. A carbon dioxide molecule is heavier than an oxygen molecule. Which sample fills the larger volume, or do they fill the same? Say why.
:::
