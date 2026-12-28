---
title: The limit put to a test
---

A biologist in Dresden photographs a planarian from above and measures its length and its area. Then the worm is dried and weighed. Fifty-two worms went this way, from \qty{1.9}{mm} to \qty{20.4}{mm} long, all of the species *Schmidtea mediterranea* [@thommen2019]. The study asked how energy is stored in small and large worms. But its table can answer our question too, because area and mass together give a thickness.

## Fifty-two worms

A sheet has the volume area times thickness. So its mean thickness is volume divided by area. For the volume we use the mass: a living worm weighs 3.75 times as much as the dried one, on average, and one cubic millimetre of worm weighs a little more than a milligram.

::: example ex:a1-06-thickness-of-a-worm (How thick is a worm of 12 mm?)
One of the 52 worms was \qty{12.32}{mm} long. Its area was \qty{18.10}{mm^2} and its dry mass \qty{1.985}{mg}. Alive it had about $3.75 \times 1.985 = 7.44$ mg. We take \qty{1.05}{mg} for each cubic millimetre, which is an assumption about soft animals. The volume is then $7.44/1.05 = 7.09$ cubic millimetres, and the mean thickness is
$$ \frac{7.09}{18.10} = 0.392. $$
That is about 0.39 mm. It is a mean over the whole body. The worm is thicker along its middle line and thinner at the edge.
:::

@fig:a1-06-thickness shows all of them.

::: figure fig:a1-06-thickness {fig=a1-06-thickness width=1 alt="A plot of thickness in millimetres, from 0 to 1, against length in millimetres, from 0 to 22, with 52 points. Short worms of 2 to 5 millimetres lie between 0.03 and 0.21 millimetres. The points rise to the right and level off between 0.4 and 0.53 millimetres for worms longer than 14.9 millimetres. A straight dashed line at 0.86 millimetres runs above all the points and is marked as the greatest thickness of the model."}
Mean thickness of 52 planarians against their length, calculated from the area and the dry mass in the data of Thommen and others [@thommen2019]. The dashed line is the greatest thickness of @ex:a1-06-one-worm. The data set is `planarian-size`.
:::

What do you see? Small worms are thin, and longer worms are thicker. From about \qty{15}{mm} on the thickness hardly grows any more, though the length does. The 14 longest worms measure 0.41 to 0.53 mm. No point comes near the line.

Compare the first and the last part of the plot. A worm of 4 mm had a thickness of 0.09 mm, and one of 20 mm had 0.43 mm. The length went up five times, the thickness about five times as well. But from 15 to 20 mm only the length and the area go up. A round animal that keeps its form while it grows cannot do that.

## What the test says, and what it does not say

The model said: no thicker than about 0.9 mm in good water. The worms obey. But a rule that forbids 0.9 mm does not explain why a worm stops at 0.5.

- *The model has the best case.* It gives the skin the full oxygen of the air. Under a stone, in warm water, or in mud there is less. At half the oxygen, the limit falls by a factor of $\sqrt{0.5} = 0.71$, to about 0.6 mm.
- *Water sticks.* Next to each surface lies a thin film of water that hardly moves, and oxygen has to cross it by diffusion too. The beating hairs stir this film.
- *The mean hides the thickest place.* The middle line of the body is thicker than the mean, and there the throat lies.
- *Use changes.* The number for $m$ is that of a quiet worm of another species. Worms that have eaten or that crawl use more. And large planarians use less for each milligram than small ones [@thommen2019].
- *Other reasons to be thin.* Hairs must carry the body, and food must reach each cell from the gut. A thickness of 0.5 mm can come from one of these.

So the limit is a ceiling. The worms live in the room below it, and other causes decide where.

::: remark rem:a1-06-lower-use
The numbers for $m$ differ between studies. A study from 2020 found 13 and 27 microlitres of oxygen for each gram in an hour, for two species of planarians at \qty{18}{°C} [@lewallen2020]. Our example used 170. With a use eight times smaller the limit is $\sqrt{8} = 2.8$ times larger, about 2.4 mm. Always ask which animal was measured, and how.
:::

## A test with less oxygen

A plot of living worms shows a match. It is no experiment. For that, somebody has to change the oxygen. If the model is right, a body far below its limit should have oxygen to spare: its cells should go on as before while the water loses most of its oxygen.

::: evidence ev:a1-06-less-oxygen (Does a tiny flatworm notice when oxygen gets scarce?)
*Question.* Does a small flatworm use less oxygen as soon as the water holds less?

*Method.* Rivera-Ingraham and others worked with *Macrostomum lignano*, a tiny flatworm that lives between the grains of sand on the shore [@riveraingraham2013]. They closed 20 worms at a time into a glass well with a tenth of a millilitre of sea water. A spot in the well that glows more weakly when there is much oxygen gave the oxygen in the water, without a needle. The worms used it up little by little. Ten groups were measured.

*Control.* One more well with the same sea water and the same spot, and no worms. It shows how much the reading changes by itself.

*Result.* Water that is full of air has an oxygen pressure of \qty{21}{kPa}. Between about \qty{12.5}{kPa} and \qty{3}{kPa} the worms used oxygen at the same rate. Only at \qty{1.4}{kPa}, with an uncertainty of 0.3, did the oxygen become too little, and the use fell. In water richer than \qty{13}{kPa} they used more.

*Rules out.* That such a worm lives at the edge of its supply in normal water. It could lose more than nine tenths of the oxygen before its cells went short.

*Open.* The study did not measure oxygen inside the worms, so it does not show where the first cells go short. Why the use rises in rich water is not settled either.
:::

Does this fit the formula? At \qty{1.4}{kPa} the water holds $1.4/21 = 0.067$ of the oxygen of the example, one fifteenth. The limit goes with the root, and $\sqrt{0.067} = 0.26$. So the greatest thickness there would be about a quarter of the one in rich water, some 0.2 mm if the cells use as much as those of *Dugesia*. We have no measured thickness for this worm, but an animal that slips between grains of sand cannot be thick. The model passes, but a probe in the tissue of a flatworm would be a sharper test. We found no such measurement.

## The thick ones

A good rule should also be tried on the cases that hurt. A flatworm in the depths of Lake Baikal is \qty{3.3}{mm} thick, and some planarians that live on land reach \qtyrange{2.3}{4}{mm} [@sluys2019]. Most of these were measured on preserved animals, whose form may have changed. Yet they are about three to five times as thick as our line allows.

Has the model failed? Turn it round, and let it ask a question. To be 3.3 mm thick in water full of air, a body has to use less oxygen than *Dugesia*, by the square of the ratio:
$$ (3.3/0.86)^2 = 14.7. $$

About fifteen times less. That is possible in cold water with a sluggish body, but nobody has measured it in this animal. The other way out is to break a rule of the model. Fluid between the cells may be squeezed about when the worm moves. Branches of the gut carry water in. Cells in the middle can also live for a while without oxygen, as your muscles do in a sprint. In flatworms that live as parasites, oxygen falls from the skin to the inside, and the inner tissue lives mostly without it [@martinezgonzalez2022].

So the next step is to measure how much oxygen the thick ones use.

::: check chk:a1-06-warm-pond
In a warm pond at night the water holds a quarter of the oxygen of @ex:a1-06-one-worm. What is the greatest thickness there, if the worm uses the same?
:::

::: check chk:a1-06-empty-well
What would you have to think if the well with no worms had lost as much oxygen as the wells with worms?
:::

::: check chk:a1-06-match-is-no-proof
All 52 worms lie below the line. A friend says: "So lack of oxygen is the reason why planarians are thin." What is wrong with the word "so"?
:::
