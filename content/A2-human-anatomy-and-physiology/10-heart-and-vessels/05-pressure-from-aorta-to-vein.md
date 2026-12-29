---
title: Pressure from aorta to vein
---

Stephen Hales was the curate of a small country parish in England. In the first half of the 18th century he put a brass pipe into the artery of a living horse and fixed a glass tube on top, nine feet tall. The blood rose in the tube "to a height of eight feet three inches above the left ventricle of the heart" [@rcpehales]. That is \qty{2.51}{m}, far above the heads of the people who stood round. No committee would allow this trial today. A cuff round the arm tells us the same.

## A column of blood, a column of mercury

A pressure can be told as the height of a column that it holds up. Mercury is about 13 times as heavy as blood, so its column is 13 times shorter.

::: example ex:a2-10-hales-horse (Hales's horse in the units of today)
Blood has 1.06 times the density of water, and mercury 13.6 times. The column of \qty{2510}{mm} of blood weighs as much as a column of mercury of
$$ \qty{2510}{mm} \times 1.06 / 13.6 = \qty{196}{mm}. $$
The pressure in the horse was about \qty{196}{mmHg}, or \qty{26}{kPa}. The animal was held down and in pain, so this is not its pressure at rest.
:::

::: definition def:a2-10-blood-pressure (Blood pressure) {lean="none: a definition of a measured quantity"}
**Blood pressure** is the pressure of the blood on the wall of a vessel, above the pressure of the air. If no vessel is named, it is the pressure in a large artery at the height of the heart. It is written as two numbers: the *systolic* one, the highest in a beat, over the *diastolic* one, the lowest.
:::

A common example is 120/80 mmHg. You know both numbers from @fig:a2-10-one-beat: they are the top and the bottom of the curve of the aorta. In 1896 Scipione Riva-Rocci brought in a cuff that is pumped up round the upper arm and presses the artery shut [@rcpehales]. The pressure in the cuff at which the pulse goes is the systolic one, and nobody has to be cut. The cuffs of today work with the same idea.

Why does the pressure in the aorta not fall to zero between two beats? The ventricle rests, and its own pressure is near zero. The answer is in the wall. The aorta is elastic. Each stroke stretches it, and while the heart rests, the wall springs back and pushes the blood on. So the vessels get blood all the time from a pump that works a third of the time.

The time spent near 80 is longer than the time near 120. So the mean over the beat is not 100 but about \qty{93}{mmHg} [@openstaxpressure].

## Where is the pressure spent?

From the aorta to the right atrium the pressure falls from 93 mmHg to nearly nothing. @fig:a2-10-pressure-and-area follows it along the way, and below it the area and the speed.

::: figure fig:a2-10-pressure-and-area {fig=a2-10-pressure-and-area width=1 alt="Three graphs, one above the other, with the same stations from left to right: aorta, small arteries, arterioles, capillaries, venules, small veins, great veins. Top: the pressure is about 93 millimetres of mercury in the aorta, 85 at the arterioles, falls to 35 at the entry of the capillaries, 17 at the venules and close to 0 in the great veins. Middle: the total area is 2.5 square centimetres in the aorta, 40 in the arterioles, 2,500 in the capillaries, 250 in the venules and 8 in the great veins, on a scale where each step is ten times. Bottom: the speed is 33 centimetres a second in the aorta, 0.03 in the capillaries and 10 in the great veins, on the same kind of scale."}
Pressure, total area and speed along the way of the blood through the body. The areas are textbook values for an adult at rest [@guyton2011], and the speeds are \qty{5}{L/min} divided by them. The pressures between the stations are drawn, not measured. Two of the scales go up in steps of ten.
:::

The steepest fall is not in the capillaries. It is in the *arterioles*, the last small arteries before them. They are up to \qty{30}{\micro m} wide inside and have a coat of muscle [@openstaxvessels]. In them the pressure drops from about 85 to about \qty{35}{mmHg}.

Why there? In a narrow tube the whole stream rubs on the wall. For a given flow the resistance goes with one over the fourth power of the radius: half the radius means 16 times the resistance [@openstaxpressure]. A capillary is thinner still, and one capillary resists more than one arteriole. But the capillaries lie side by side in thousands of millions, and many doors side by side let a crowd through.

::: example ex:a2-10-a-little-tighter (A tenth narrower)
The muscle of an arteriole pulls and makes the radius smaller by a tenth. The resistance becomes $1/0.9^4 = 1.52$ times as large. With the same pressure in front of it, a third less blood gets through. If the muscle relaxes and the radius grows by a tenth, the resistance falls to $1/1.1^4 = 0.683$ of what it was, and nearly half as much again gets through.
:::

So the arterioles are the taps of the body. In a hot bath those of the skin open, and the pressure falls. Small changes in their muscle decide which organ gets how much, and all of them together set the pressure behind them. A simple rule ties it together: *mean pressure = output × resistance of all the vessels*.

::: example ex:a2-10-total-resistance (The resistance of the whole body)
At rest the mean pressure is \qty{93}{mmHg}, and the output is \qty{5}{L/min}. So
$$ R_\mathrm{f} = \frac{\qty{93}{mmHg}}{\qty{5}{L/min}} = \qty{18.6}{mmHg.min/L}. $$
Each litre a minute costs a push of about \qty{19}{mmHg}. On the stairs the output can rise to three times as much, and the pressure does not become three times as high. So the resistance must fall, and it does: the arterioles of the leg muscles open.
:::

## Why the blood is slow where it matters

Now the second prediction. In the thinnest vessels the blood is slowest. That sounds wrong, for water from a hose gets faster when you press the end together with your thumb. The thumb narrows *one* stream. The vessels do the opposite: they branch.

::: derivation der:a2-10-slow-in-capillaries (The speed at each station) {lean="none: an application of conservation of volume to a branching tube"}
1. Cut all the vessels of one station, for example all the capillaries, and add up the areas of the cuts. Call the sum $A$.
2. In a time $t$ the blood moves on by a length $v t$, where $v$ is its mean speed. So the volume $A v t$ passes the station.
3. The heart sends out the volume $\dot Q t$ in the same time. No blood is lost on the way, and none piles up for long. So the same volume passes each station: $A v t = \dot Q t$.
4. Divide by $A t$:
$$ v = \frac{\dot Q}{A}. $$

The speed depends on the *total* area and not on the width of one vessel. Where the area is a thousand times as large, the blood is a thousand times as slow.
:::

::: example ex:a2-10-speed-in-capillaries (From the aorta to the capillaries)
An output of \qty{5}{L/min} is \qty{83}{cm^3/s}. All capillaries together have a cut of about \qty{2500}{cm^2}, a square of half a metre on each side, and the aorta has \qty{2.5}{cm^2} [@guyton2011]. So the speed in the aorta is $83/2.5 = 33$ centimetres in a second, a slow walk. In the capillaries it is
$$ v = \frac{\qty{83}{cm^3/s}}{\qty{2500}{cm^2}} = \qty{0.033}{cm/s}, $$
a third of a millimetre in a second. A garden snail is faster.
:::

Does this agree with what is seen? In 1986 Jan Östergren and Bengt Fagrell filmed capillaries at the root of the nail in 64 healthy people of 20 to 82 years. The red cells moved at \qty{0.60}{mm/s} at rest, with a standard deviation of \qty{0.51}{mm/s} [@ostergren1986]. So the sum has the right size, and people and moments differ widely. The skin of a finger is not the whole body either.

How long does a red cell stay in a capillary? The capillaries hold about 5 percent of the blood [@icrp89], and all the output runs through them.

::: estimate est:a2-10-time-in-a-capillary (Time for the exchange)
The reference man has \qty{5.3}{L} of blood, so the capillaries hold $\qty{5300}{mL} \times 0.05 = \qty{265}{mL}$. The output fills them anew each
$$ t = \frac{\qty{265}{mL}}{\qty{83}{mL/s}} = \qty{3.2}{s}. $$
A small molecule crosses the \qty{10}{\micro m} of a cell in about a tenth of a second ([[diffusion-time]], Volume C1). So there is time enough for the exchange, with a reserve for the stairs.
:::

## The way home

Behind the capillaries little push is left, about \qty{17}{mmHg} or less. The venules join into veins, the area shrinks, and the blood gets faster again. Veins are wide and soft, and at rest they hold about two thirds of all the blood [@openstaxvessels].

Now stand up. From your heart to your ankle there is a column of blood of more than a metre, and its weight presses on the veins of the foot. In nine people who stood still, a vein of the calf had \qty{70}{mmHg} [@tauraginskii2023]. How does blood get up from there? Two things help. The veins have valves, as Harvey saw. And they lie between muscles. When the calf pulls, it squeezes the veins, and the valves let the blood go one way only. In the same nine people the pressure in the vein sank to between 17 and \qty{29}{mmHg} at times when they walked [@tauraginskii2023]. Your calf is a pump.

When you stand up, up to 15 percent of the blood sinks into the lower body within a short time [@icrp89]. Less comes back to the heart, the stroke gets smaller, and the pressure at the neck falls. Sensors in the wall of the great arteries feel the smaller stretch and report it to the brain. Within a few beats the vagus lets go, the pulse rises, and the arterioles tighten. This is a loop of [[negative-feedback]], as in Chapter 2. Sometimes you catch it at work: the room goes grey for a second when you jump out of bed. If this happens often, tell a doctor or nurse.

::: check chk:a2-10-two-tubes
A pipe with a cut of \qty{4}{cm^2} splits into 10 pipes of \qty{2}{cm^2} each. Is the water in the branches faster or slower, and by which factor?
:::
