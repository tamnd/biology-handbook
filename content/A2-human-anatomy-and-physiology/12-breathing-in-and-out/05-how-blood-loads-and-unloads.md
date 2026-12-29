---
title: How blood loads and unloads
---

You climb four flights of stairs with a heavy bag. At the top your heart hammers and your legs burn. Your leg muscles asked for ten times as much oxygen, and they got it. Yet your blood holds hardly more of it than before. It *left more behind*.

In a litre of blood that leaves the lung there are about \qty{200}{mL} of oxygen. Nearly all of it sits on [[haemoglobin>]]. How much of it goes depends on the pressure of oxygen round it.

## A curve with a flat top

Shake a drop of blood with gas that holds a little oxygen, and measure which share of the places on the haemoglobin is taken. Repeat it with more and more oxygen. The share is the *saturation*. Plot it against the pressure, and you get @fig:a2-12-oxygen-curve.

::: definition def:a2-12-oxygen-dissociation-curve (Oxygen dissociation curve) {lean="none: a measured curve; the box on the slope below treats a formula that is fitted to it"}
The **oxygen dissociation curve** of blood shows the saturation of its haemoglobin, the share of the binding places that hold oxygen, for each partial pressure of oxygen. The pressure at which half of the places are taken is called $P_{50}$. In human blood under the standard conditions it is about \qty{27}{mmHg}.
:::

::: figure fig:a2-12-oxygen-curve {fig=a2-12-oxygen-curve width=1 alt="Panel a: saturation of haemoglobin against the partial pressure of oxygen from 0 to 100 millimetres of mercury. The curve is shaped like a stretched S: flat at the start, steep between 15 and 45, and nearly flat above 70. Dots mark the lungs at 95 with 97 percent, the mixed blood at rest at 40 with 75 percent, and a hard-working muscle at 20 with 32 percent. Panel b: the same curve and a second one shifted to the right, for a warm and acid muscle. At 20 the second curve lies clearly lower."}
(a) The curve of human blood at 37 degrees and pH 7.40, from the equation of Severinghaus [@severinghaus1979]. (b) The formula of Hill with $P_{50}$ at 26.8 and, for a warm and acid muscle, at 35. The second number is made up to show the direction.
:::

Read the curve from the right. In the lung, at \qty{95}{mmHg}, 97 of 100 places are taken. Now let the pressure fall to 60, by more than a third. Still 91 of 100 places are taken. So a village in the hills hardly changes the load of your blood.

Below that the ground gets steep. The blood that comes back to the right heart of a resting person has about \qty{40}{mmHg}, and 75 of 100 places are taken. So it has given away only a *quarter*. This was the second question on your paper. If the pressure falls by another 20, the blood lets go of almost twice as much, another 43 of the 100.

| Where the blood is | Oxygen, mmHg | Places taken, of 100 | Oxygen, mL in a litre | Unloaded since the lung, mL |
| --- | --- | --- | --- | --- |
| leaving the lung | 95 | 97 | 200 | 0 |
| back in the heart, at rest | 40 | 75 | 154 | 46 |
| leaving a hard-working muscle | 20 | 32 | 66 | 134 |
| leaving a muscle at the limit | 10 | 10 | 20 | 180 |

The table takes blood that can bind \qty{205}{mL} in a litre and the curve at rest. In round numbers the unloading at rest is 50. With \qty{5}{L} of blood in a minute this makes $5 \times 50 = 250$ millilitres of oxygen, the need of a resting adult.

::: example ex:a2-12-stairs-sum (Two ways to get more)
At rest the heart pumps \qty{5}{L} a minute, and each litre leaves \qty{46}{mL} behind. That is $5 \times 46 = 230$ millilitres a minute.

In a hard run the heart pumps \qty{20}{L}, and each litre leaves 134 behind: $20 \times 134 = 2680$ millilitres a minute. The oxygen grew by a factor of $2680/230 = 11.7$. The heart gave a factor of 4, and the curve gave the other factor, $134/46 = 2.9$.
:::

What do measurements say? In 17 studies with 154 healthy men under 40 at full effort, arterial blood held \qty{203}{mL} in a litre, and the mixed blood that came back only \qty{42}{mL} [@skattebo2020]. Most women have less haemoglobin than most men, so a litre of their blood carries less (Chapter 9, Blood).

## The slope in the middle

What makes the middle steep? In 1910 Archibald Hill proposed it to describe the curve [@hill1910]:
$$ S = \frac{p^n}{P_{50}^n + p^n}. $$ {#eq:a2-12-hill}
Here $S$ is the saturation, a number between 0 and 1, and $p$ is the pressure of oxygen. The number $n$ tells how strongly the binding places help each other. For $n = 1$ each place binds for itself. For human blood $n$ is about 2.7.

::: proposition prop:a2-12-steepest-in-the-middle (The slope at the half-way point)
Let $n \ge 1$ and $P_{50} > 0$, and let $S = p^n/(P_{50}^n + p^n)$ for $p > 0$. Then $S = 1/2$ at $p = P_{50}$, and the slope of the curve there is
$$ \frac{dS}{dp} = \frac{n}{4\,P_{50}}. $$
:::

::: proof
*Step 1: the half-way point.* Put $p = P_{50}$ into the formula. The top is $P_{50}^n$, and the bottom is $P_{50}^n + P_{50}^n = 2\,P_{50}^n$. So $S = 1/2$.

*Step 2: a handier form.* Divide the top and the bottom by $p^n$, which is not zero. With $u = (P_{50}/p)^n$ this gives $S = 1/(1 + u)$.

*Step 3: how $u$ changes.* We have $u = P_{50}^n\,p^{-n}$. The rule for powers gives
$$ \frac{du}{dp} = -n\,P_{50}^n\,p^{-n-1} = -\frac{n\,u}{p}. $$

*Step 4: how $S$ changes.* The derivative of $1/(1 + u)$ with respect to $u$ is $-1/(1 + u)^2$. By the chain rule
$$ \frac{dS}{dp} = -\frac{1}{(1 + u)^2} \times \left(-\frac{n\,u}{p}\right) = \frac{n}{p} \times \frac{u}{(1 + u)^2}. $$

*Step 5: at the half-way point.* At $p = P_{50}$ we have $u = 1$, so $u/(1 + u)^2 = 1/4$. This gives $dS/dp = n/(4\,P_{50})$.
:::

The proof is about the formula. That blood follows it in its middle part is a matter of measurement, and at both ends it fits less well.

Step 4 says more. The product of slope and pressure is $n\,u/(1 + u)^2$, and this is largest when $u = 1$. So a fall of the pressure by the same *share*, say by a tenth, empties the most places at $P_{50}$. For a fall by one millimetre the steepest place lies a little lower, at about \qty{20}{mmHg}.

::: example ex:a2-12-slope-numbers (What one millimetre is worth)
With $n = 2.7$ and $P_{50} = \qty{26.8}{mmHg}$ the slope in the middle is $2.7/(4 \times 26.8) = 0.025$ for each mmHg. So 25 of 1,000 places are emptied when the pressure falls by one millimetre. In a litre of blood with room for \qty{205}{mL} that is $0.0252 \times 205 = 5.2$ millilitres of oxygen. In the lung, at \qty{95}{mmHg}, the same millimetre is worth 29 times less.
:::

With $n = 1$ the curve would have no flat top and no steep middle. Between 95 and \qty{20}{mmHg} such blood would unload 35 of 100 places, and real blood unloads 66 by the formula of Hill. The difference comes from [[cooperative-binding>]], the working together of the places.

## Two shapes of one molecule

How can one place know that another is taken? The answer is in the shape. Haemoglobin is made of four chains, two of the kind alpha and two of the kind beta, and each holds one iron atom in a flat ring, the haem. @fig:a2-12-haemoglobin-pair shows the molecule without and with oxygen.

::: figure fig:a2-12-haemoglobin-pair {fig=a2-12-haemoglobin-pair width=1 alt="Two drawings of haemoglobin as ribbons, side by side. In each, a pale grey pair of chains stands behind, and a coloured pair, one alpha and one beta chain, stands in front with two haem groups. In the left drawing, without oxygen, a dashed line joins the two irons of the front pair. In the right drawing, with oxygen, the same dashed line is drawn again, and a solid line joins the irons as they lie now. The pair has turned by about thirteen degrees."}
Human haemoglobin without oxygen (left, entry 2HHB of the Protein Data Bank) and with oxygen (right, entry 1HHO) [@fermi1984; @shaanan1983]. The grey pairs of chains are laid on each other. The dashed line on the right joins the irons of the front pair as they lie on the left, and the solid line joins them as they lie with oxygen.
:::

Without oxygen the iron stands a little out of the plane of its ring, by \qty{0.04}{nm} [@fermi1984]. When oxygen binds, the iron moves into the ring and pulls a part of the chain with it. The two pairs of chains then turn against each other. In the new shape the other irons take up oxygen more easily. On the way out, once some are gone, the rest follow. Volume M1 tells this story in full.

## A muscle that asks for more

A muscle at work makes carbon dioxide and acid, and it is warm. All three favour the shape without oxygen. The curve moves to the *right*: at the same pressure the blood holds less. Christian Bohr and two co-workers, Karl Hasselbalch and August Krogh, saw this for carbon dioxide in 1904 [@bohr1904].

Take a made-up shift of $P_{50}$ from 26.8 to 35. By the formula of Hill the saturation at \qty{20}{mmHg} then falls from 0.31 to 0.18. This frees another $(0.31 - 0.18) \times 205 = 27$ millilitres in each litre. In the lung, at \qty{95}{mmHg}, the shifted curve would still give 0.94.

So nobody has to tell the blood which muscle works. The muscle marks itself by its own waste. In the lung the carbon dioxide leaves, the blood cools a little, and the curve moves back. This helps to explain why the men at full effort came down to 42, below the 66 of the table.

::: check chk:a2-12-read-the-curve
Use the table. How much oxygen does a litre of blood give away when the pressure falls from 95 to \qty{40}{mmHg}, and how much when it falls from 40 to \qty{20}{mmHg}? Which fall in pressure is larger?
:::

::: check chk:a2-12-carbon-monoxide
Carbon monoxide from a bad stove holds on to haemoglobin about 200 times as tightly as oxygen does. It also makes the other places in the same molecule keep their oxygen. Why is a person in danger although half of the places still carry oxygen?
:::
