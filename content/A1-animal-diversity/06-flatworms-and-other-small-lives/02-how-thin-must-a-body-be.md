---
title: How thin must a body be?
---

Look at the worm in the stream again. It lies flat on the stone, and water flows over it. On its skin the water is full of oxygen. Half a millimetre further in, a muscle cell uses oxygen in each second. How does the oxygen get from here to there?

Nothing carries it. There is no blood, and no pipe with air. The molecules of oxygen wander: each one is knocked about by its neighbours and moves now this way, now that way. This is [[diffusion>]]. Volume C1 measures it. More molecules set out from where there are many than from where there are few. So oxygen drifts from the skin, where there is much, to the middle, where there is little.

## Two things that pull against each other

On its way in, oxygen meets hungry cells. The cells next to the skin take their share first, and what is left wanders on. Now make the worm thicker. Two things get worse at the same time. There are more cells that need oxygen behind the same piece of skin. And the way to the last of them is longer.

@fig:a1-06-oxygen-sheet shows three sheets of the same tissue in the same water.

::: mechanism mech:a1-06-three-sheets (What happens when a living sheet gets thicker)
1. The sheet is thin. Oxygen comes in through both faces, the cells use some on the way, and much is left in the middle.
2. The sheet is thicker. More cells use more oxygen, and the middle gets the last of it. The sheet is as thick as it can be.
3. The sheet is too thick. All the oxygen is used up before it reaches the middle. The cells of the core get none.

::: figure fig:a1-06-oxygen-sheet {fig=a1-06-oxygen-sheet width=1 alt="Three panels side by side. Each shows a slab of tissue between two layers of water, and beside it a curve of the oxygen from the upper skin to the lower skin. Panel a, a sheet of 0.50 millimetres: the curve sinks to 66 per cent in the middle. Panel b, a sheet of 0.86 millimetres: the curve reaches zero at the middle. Panel c, a sheet of 1.40 millimetres: the curve reaches zero 0.43 millimetres below each skin, and a pale core of 0.54 millimetres lies between."}
Oxygen in three sheets of living tissue, calculated with the numbers of @ex:a1-06-one-worm. The curve to the right of each sheet gives the oxygen at each depth, as a share of the oxygen in the water. The hatched core gets none. The thicknesses are to one scale.
:::
:::

The curve in panel (a) is steep at the skin and flat in the middle. Why? Through the skin must pass all the oxygen that all the cells behind it use. Half way to the middle, only half of these cells are still waiting, so half the flow is enough. In the middle itself nothing passes, for the cells beyond it are fed from the other face.

## The model

A model leaves things out in order that one question gets a clear answer. Here are its rules.

::: model mod:a1-06-still-sheet (A living sheet with oxygen on both faces) {lean="none: a list of assumptions about tissue"}
1. The body is a flat sheet of the thickness $h$. It is so wide that its edges do not matter.
2. The water at both faces always holds the same concentration of oxygen, $c$.
3. Inside, oxygen moves by diffusion only, with the [[diffusion-coefficient>]] $D$. Nothing stirs.
4. Each cubic metre of tissue uses the same amount of oxygen in each second, $m$, as long as any is there.
:::

More oxygen in the water should allow a thicker sheet. So should faster diffusion. Hungrier cells should make the limit thinner.

::: derivation der:a1-06-greatest-thickness (The greatest thickness) {lean="none: the steps use the mean of an even fall and no calculus"}
Follow the oxygen that enters through one square metre of the upper skin. It has to feed the tissue below this square down to the middle.

*Step 1: how much must come in?* The tissue between the skin and the middle has the volume $h/2$ cubic metres, because its area is one square metre. In each second it uses $m \times h/2$. All of this passes the skin.

*Step 2: how steep must the fall be?* The steepness says how much the concentration sinks for each metre of way. In diffusion the flow through a square metre is $D$ times this steepness. So at the skin the steepness is
$$ \frac{m \, h}{2D}. $$

*Step 3: how steep is it further in?* The flow gets smaller evenly on the way, for each layer of cells takes the same amount. At the middle it is zero. So the steepness also falls evenly from its value at the skin to zero, and its mean is half of the value at the skin:
$$ \frac{m \, h}{4D}. $$

*Step 4: how much is lost on the way?* The whole fall is the mean steepness times the way, and the way is $h/2$:
$$ \frac{m \, h}{4D} \times \frac{h}{2} = \frac{m \, h^2}{8D}. $$

*Step 5: the limit.* The fall cannot be larger than $c$, for a concentration does not go below zero. At the greatest thickness the fall is $c$, and the middle gets the last molecule. So $m h^2/(8D) = c$, and therefore
$$ h = \sqrt{\frac{8 D c}{m}}. $$ {#eq:a1-06-greatest-thickness}
:::

From one face to the middle it is half of that, $\sqrt{2Dc/m}$. If the worm sits on a stone that lets no oxygen through, and only its back can breathe, then the whole sheet can be no thicker than this half.

Look at the root. Four times the oxygen gives twice the thickness, and not four times. This answers the first question of the prediction. The reason is step 4: a sheet of double thickness has twice the cells to feed, and twice the way to them. That is four times the fall.

## One worm, with numbers

Now put in what people have measured.

| What | Value | Where it comes from |
| --- | --- | --- |
| $D$, speed of diffusion of oxygen in tissue | \qty{0.7e-9}{m^2/s} | about a third of the value in water, from measurements on frog tissue [@sluys2019; @kihara2014] |
| $c$, oxygen in water that is full of air, \qty{20}{°C} | \qty{0.28}{mol/m^3} | 9 mg in each litre [@sluys2019] |
| $m$, use by *Dugesia gonocephala*, \qty{15}{°C} | \qty{2.1e-3}{mol/(m^3 s)} | \qty{170}{\micro L} for each gram of worm in one hour [@sluys2019] |

::: example ex:a1-06-one-worm (The greatest thickness of a stream flatworm)
The inputs are $D = \qty{0.7e-9}{m^2/s}$, $c = \qty{0.28}{mol/m^3}$ and $m = \qty{2.1e-3}{mol/(m^3 s)}$. So
$$ h = \sqrt{\frac{8 \times \qty{0.7e-9}{m^2/s} \times \qty{0.28}{mol/m^3}}{\qty{2.1e-3}{mol/(m^3 s)}}} = \qty{8.6e-4}{m}. $$
That is 0.86 mm, a little less than a millimetre. From the skin to the middle it is half of that, 0.43 mm.

*What if the worm is half a millimetre thick?* The fall goes with the square of the thickness. So the middle loses a share of $(0.50/0.86)^2 = 0.34$ of the oxygen and keeps 0.66, or 66 per cent.
:::

The number belongs to this worm and this water. Hungrier cells have a smaller limit. Volume C1 tells of small balls of cancer cells that use about 18 times more than this worm. Oxygen reached only \qty{0.23}{mm} into them [@grimes2014].

A round worm has skin on all sides, so it can be thicker than a sheet. The same way of thinking gives a greatest diameter of $\sqrt{16Dc/m}$, which is 1.2 mm with the numbers of the example. Both limits have the same message. Without a fluid that carries oxygen, an animal can be as long and as wide as it likes, but it cannot be thick.

## A lab with jelly

You can watch the slow half of this story in the kitchen. Colour wanders in jelly as oxygen wanders in tissue. Nothing in the jelly eats the colour, so here the question is not how far it gets, but how long it takes. Volume C1 has a lab with cubes (@lab:dye-in-gel). Here we take sheets, and compare thin with thick.

::: lab lab:a1-06-jelly-sheets (When does the pale middle disappear?) {kind=home kit=kitchen hazard=1 adult=true minutes=60 days=2 replicates=3 people=none control="three strips of each thickness in plain water, cut at the same times as the others"}
*Question.* Two sheets of jelly lie in coloured water, one \qty{4}{mm} thick and one \qty{8}{mm}. The colour enters from above and from below. When does the last pale line in the middle of each sheet disappear?

*Your prediction.* The thin sheet needs some time. Does the sheet of double thickness need the same time, twice the time, or four times the time? Write it down with a reason.

::: safety
An adult pours the hot water and cuts the jelly. Food colour stains clothes and skin: wear old clothes. Do not eat the jelly after the lab. Keep the bowls away from small children, and wash your hands.
:::

*You need.* Clear gelatine without sugar, or agar; dark food colour; two flat dishes; two wide bowls; some uncooked grains of rice; a knife; a ruler with millimetres; a clock; white paper.

*Steps.*

1. The day before, make jelly with twice the gelatine that the packet asks for. Pour a layer of \qty{4}{mm} into one dish and a layer of \qty{8}{mm} into the other. Leave both in the refrigerator for a night.
2. Measure the thickness of each layer at three places, and note it.
3. Cut twelve strips from each layer, about \qty{5}{cm} long and \qty{2}{cm} wide. Put the bowls in a cool place.
4. Lay nine strips of each thickness into coloured water, on a few grains of rice, so that the colour reaches the lower side too. Lay the other three of each into plain water. This is the control.
5. After 1 hour take out one thin strip. Rinse it, dry it, and cut it across in the middle, away from the ends. Is there a pale line between the two dark bands? Go on with a new thin strip each half hour, and with a new thick strip each hour from the fourth hour on.
6. When the pale line is gone, open two more strips of this thickness at once, so that you have three. Cut the control strips at the same time.

*Analysis.* Divide the time for the thick sheet by the time for the thin one. The depth that a wandering colour reaches grows with the square root of time. So the double way should need four times as long. The simulated dye of Volume C1 got \qty{2.8}{mm} far in 4 hours. At that rate the two bands meet in the thin sheet after about 2 hours and in the thick sheet after about 8.

*What could be wrong.* The colour has no sharp edge, so choose one shade as "pale" and keep to it. A sheet that lies on the bottom of the bowl gets colour from one side only. Warm jelly gets soft, and the rim of a strip takes colour from the side. The time is known only to the next cut.

*Cleaning.* The jelly goes into the kitchen waste, not down the sink. Wash the bowls.
:::

::: check chk:a1-06-hungry-worm
A second flatworm uses four times as much oxygen as the worm of @ex:a1-06-one-worm. What is its greatest thickness in the same water?
:::

::: check chk:a1-06-flat-middle
Why is the curve of oxygen flat in the exact middle of a sheet that gets oxygen from both faces?
:::

::: check chk:a1-06-wider
A flatworm grows to twice its width and twice its length, and its thickness stays. What does the model say about the oxygen in its middle?
:::
