---
title: NAD goes round
---

Open a bottle of beer. The alcohol in it was made in the last step of a long way, when a yeast cell put two hydrogens on a small molecule called acetaldehyde.

$$\mathrm{CH_3CHO + NADH + H^+ \rightarrow CH_3CH_2OH + NAD^+}$$

The enzyme is alcohol dehydrogenase. The hydrogen with its two electrons comes from NADH, the full form of the carrier. After the step the carrier is empty, $\mathrm{NAD^+}$, and it drifts away. This section follows it.

## A shuttle between two enzymes

Yeast has only a small stock of the carrier, and each molecule of alcohol empties one. If the empty ones stayed empty, the yeast would stop after a second or so. It does not stop, because another enzyme fills them again. Earlier on the way from sugar to alcohol, an enzyme takes a hydride off a piece of the sugar and puts it on $\mathrm{NAD^+}$. What one enzyme fills, the other empties (@fig:m1-13-nad-shuttle).

::: figure fig:m1-13-nad-shuttle {fig=m1-13-nad-shuttle width=1 alt="Two plum enzymes, left and right, joined by a ring of two arrows. On the left enzyme a piece of sugar gives a hydrogen with two electrons. The upper arrow carries NADH, the full carrier with a red hydrogen, to the right. On the right enzyme acetaldehyde becomes ethanol. The lower arrow carries the empty carrier NAD plus back to the left."}
One carrier between two enzymes. On the left an enzyme takes a hydride off a piece of sugar and fills $\mathrm{NAD^+}$. On the right alcohol dehydrogenase uses the hydride to make alcohol. The hydride is the red dot. The carrier goes round, and the sugar and the alcohol pass through. Not to scale.
:::

@fig:m1-13-nad-shuttle shows why a loose helper is useful. It ties two reactions together: the first cannot run without the second. That is why yeast in a closed bottle makes alcohol at all. The alcohol is what is left when the carrier has been emptied.

For the enzyme, $\mathrm{NAD^+}$ is a guest like any substrate. It binds, reacts and leaves, and it has its own rate and its own $K_\mathrm{M}$. Some books call such a coenzyme a cosubstrate.

## A shadow at 340 nanometres

How can you watch a molecule of this size at work? By its shadow. NADH swallows ultraviolet light with a wavelength of 340 nanometres. $\mathrm{NAD^+}$ does not. So the moment a hydride lands on the ring, the solution grows darker for this light, and when the hydride leaves it grows clearer.

The rule is the one from the laboratory of F3 for [[spectroscopy]]: the absorbance is the concentration times the length of the path of light, times a constant of the substance. For NADH the constant is 6,220 litres per mole and centimetre. Bernard Horecker and Arthur Kornberg measured it in 1948 [@horecker1948], and it is still used every day.

::: example ex:m1-13-shadow (From a shadow to a rate)
An example with made-up numbers. You put acetaldehyde, NADH and a drop of enzyme into a small glass box \qty{1}{cm} wide. At 340 nanometres the absorbance falls from 0.750 to 0.439 in one minute.

*How much NADH was there at first?* $0.750/6220 \approx 1.21 \times 10^{-4}$ moles per litre, or 121 micromoles per litre.

*How much has been used?* The fall is $0.750 - 0.439 = 0.311$, and $0.311/6220 = 5.0 \times 10^{-5}$. So 50 micromoles per litre are gone in one minute.

*How much alcohol was made?* One for each NADH, so 50 micromoles per litre. You never measured alcohol. You counted the carrier.
:::

## Does the hydrogen go straight across?

The drawing shows a hydrogen that jumps from the alcohol to the ring. But it could also go into the water, and the ring could take another one out of the water. The two ways give the same products. How do you tell them apart? You paint the hydrogen.

::: evidence ev:m1-13-deuterium (Does the hydrogen pass through the water?)
*Question.* Does the hydrogen go directly from ethanol to the ring of $\mathrm{NAD^+}$?

*Method.* Harvey Fisher, Eric Conn, Birgit Vennesland and Frank Westheimer made ethanol with two atoms of deuterium, heavy hydrogen, on the carbon that reacts. They gave it to yeast alcohol dehydrogenase with $\mathrm{NAD^+}$ in normal water, and then counted the deuterium in the coenzyme [@fisher1953].

*Control.* The same coenzyme filled by a chemical in place of the enzyme. A chemical has no pocket and puts the hydrogen on either side of the flat ring.

*Result.* The coenzyme filled by the enzyme held one atom of deuterium in each molecule. The other one stayed in the acetaldehyde. When this coenzyme was used to make alcohol from normal acetaldehyde, all of its deuterium went into the alcohol. The coenzyme filled by the chemical lost only about half of its label to the enzyme [@simoni2004].

*Rules out.* A way through the water. There the heavy atoms would be lost among countless light ones. It also rules out that the enzyme takes the hydrogen from either side of the ring.

*Open.* The experiment tells where the hydrogen comes from and where it goes. It does not show that the electrons move with it in one step.
:::

The result holds a surprise. The two hydrogens on the carbon of ethanol look the same. The enzyme can tell them apart. It took one and left the other, each time the same one. In the pocket the molecule lies in one way only, with one hydrogen towards the ring and the other away from it. The flat ring has two faces as well, and the pocket shows only one of them to the alcohol. It was the first time that anybody saw an enzyme do this [@simoni2004].

## One second per round

How busy is the carrier? Let us find out from two measurements on living yeast.

::: estimate est:m1-13-nad-round (How long does one round of NAD take?)
One gram of dry yeast that grows on sugar holds about 5.8 micromoles of $\mathrm{NAD^+}$ and 1.2 micromoles of NADH [@agrimi2011]. In another laboratory, similar yeast made 22 to 23 millimoles of alcohol for each gram of dry yeast in an hour [@elbing2004].

*The stock.* $5.8 + 1.2 = 7.0$ micromoles in a gram.

*The use.* Each alcohol empties one carrier. 22 millimoles in an hour are $22000/3600 \approx 6.1$ micromoles in a second.

*One round.* $7.0/6.1 \approx 1.1$ seconds.

The two numbers come from two strains in two laboratories, so trust the size and not the digit: about one second. In a minute a cell uses its whole stock fifty times over, and it has made no new ones.
:::

So a cell needs much sugar and little of its helpers. The sugar passes through. The helper goes round.

::: check chk:m1-13-air
Yeast in air can hand the electrons of NADH to oxygen. Does it still need to make alcohol to get its $\mathrm{NAD^+}$ back?
:::

::: check chk:m1-13-curve-up
You mix ethanol, $\mathrm{NAD^+}$ and alcohol dehydrogenase. Does the absorbance at 340 nanometres go up or down, and what do you see if you forget the enzyme?
:::
