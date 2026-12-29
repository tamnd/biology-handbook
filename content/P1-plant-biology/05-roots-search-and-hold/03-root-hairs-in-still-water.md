---
title: Root hairs in still water
---

Lay radish seeds on damp kitchen paper, cover them, and look after three days. Each young root wears a white fur. Many people throw the dish away and say that mould got in. Look closer. Mould runs over seed and paper in all directions. This fur stands only on the root, straight out, like the bristles of a bottle brush. It ends sharply a little way behind the tip. It is part of the plant, and in @sec:grow-fur-on-a-root you will grow it yourself.

::: definition def:p1-05-root-hair (Root hair) {lean="none: a term of anatomy"}
A **root hair** is a thin tube that grows out of one cell of the skin of a root. It is a part of this cell and not a cell of its own.
:::

So nothing divides here. One skin cell bulges on its outer side, and the bulge gets longer at its end. The living contents of the cell fill the tube, up to its tip. In rice a hair is 5 to 10 micrometres wide and 50 to 200 micrometres long [@yoshida1981]. Ordinary barley has hairs of half a millimetre and more. A hair lives for days, and the root under it lives on.

## How much does the fur add?

::: example ex:p1-05-surface-of-a-fur (The surface of one millimetre of bean root)
A fine root of the bean has a radius of \qty{0.145}{mm}. On each millimetre stand 49 hairs with a radius of \qty{0.005}{mm} [@leitner2010]. We take hairs that are \qty{0.5}{mm} long.

*The bare root.* The side of a cylinder is $2\pi r L$, so $2 \times 3.1416 \times 0.145 \times 1 = 0.911$ square millimetres.

*The hairs.* One hair has $2 \times 3.1416 \times 0.005 \times 0.5 = 0.0157$ square millimetres. The 49 hairs have $49 \times 0.0157 = 0.770$.

*Together.* $0.911 + 0.770 = 1.681$, and $1.681/0.911 = 1.85$.

The hairs nearly double the surface. And what do they cost? The volume of one hair is $\pi \times 0.005^2 \times 0.5$, and 49 of them make 0.0019 cubic millimetres. The millimetre of root has 0.066, so the hairs take 3 percent of that. The [[microvillus|microvilli]] of a gut make the same trade.
:::

Twice the surface is good. But it is not the main point, and to see why you must think about what lies around the root.

## The slow way through wet soil

Soil is grains with gaps between them. In moist soil a film of water clings to the grains, and air fills the rest. The minerals that a plant needs are dissolved in the film. With some of them the water of the soil is well supplied. Nitrate is one, and it comes along with the water that the root draws in.

Phosphate is the hard case. It sticks to grains of clay and iron, so the water between them holds only 1 to 10 millionths of a mole in a litre [@gerke2024]. The little that is dissolved travels by [[diffusion]], and it sticks and comes loose again all the way. Calculations for soil use a [[diffusion-coefficient]] of about \qty{1e-13}{m^2/s} [@brown2013]. In plain water it is thousands of times larger.

::: example ex:p1-05-phosphate-is-slow (How long does phosphate need?)
You know the rule from Volume C1: a typical time for a distance $x$ is $t = x^2/(2D)$.

*For a tenth of a millimetre.* This is $10^{-4}$ metres, and $(10^{-4})^2/(2 \times 10^{-13}) = 5 \times 10^{4}$ seconds, or 14 hours.

*For one millimetre.* Ten times the distance takes a hundred times as long: $5 \times 10^{6}$ seconds, or 58 days.

*For the life of a hair.* A hair of barley lives about 5 days [@brown2013], which is $4.32 \times 10^{5}$ seconds. In this time phosphate comes from as far as $\sqrt{2 \times 10^{-13} \times 4.32 \times 10^{5}} = 2.9 \times 10^{-4}$ metres, or \qty{0.3}{mm}.

A root that waits for phosphate has soon eaten a sleeve of soil a few tenths of a millimetre wide. After that it starves beside a full table.
:::

A hair does not wait. It is thin enough to grow into a gap between two grains, where a root does not fit. It brings the mouth to the food. @fig:p1-05-hair-and-phosphate compares the two after five days.

::: figure fig:p1-05-hair-and-phosphate {fig=p1-05-hair-and-phosphate width=1 alt="Two cross cuts of a root in soil, at the same scale. Soil that still holds phosphate is dotted. Left: a bare root with a narrow empty ring around it, out to 0.36 millimetres from the middle. Right: the same root with hairs, and the empty ring reaches out to 0.64 millimetres, as far as the tips of the hairs. A scale bar shows 0.5 millimetres."}
Where phosphate has gone after five days: a bare root (a) and a root with hairs (b), cut across. The rings are worked out with the values of the examples, and all the phosphate that was taken is drawn as if it came from one ring that is empty. In real soil the edge is soft. The hairs are drawn too thick.
:::

By this calculation the bare root empties about a third of a cubic centimetre of soil for each metre in five days. The root with hairs empties 1.2 cubic centimetres. That is 3.7 times as much, though the surface is not even twice as large. *Hairs help less by their surface than by their reach.*

::: simulation sim:p1-05-roothair (Ten times as far, one hundred times as long) {sim=roothair}
The program `roothair` lets phosphate move through still soil by diffusion to a root that takes up all that arrives. The numbers of a bean root and the speed of phosphate in soil are measured or used in published models [@leitner2010; @brown2013]. The length of the hairs, 0.5 mm, is a round number. It writes the results to `sims/P1/roothair/out/`. From a layer of 0.1 mm of soil, half of the phosphate arrives in 5.47 hours. From a layer of 1 mm it takes 22.8 days, one hundred times as long. In 5 days a metre of bare root takes the phosphate of 0.329 cm³ of soil. With 49 hairs on each millimetre it takes that of 1.23 cm³. The hairs give the root 1.84 times the surface and 3.73 times the phosphate.

*What it leaves out.* Water does not flow to the root, and the root and its hairs do not grow. A real root takes up phosphate only so fast, and here there is no limit. There is no other root near it, and there are no fungi, which reach much further than hairs.

*What to change.* In the folder `sims`, run `go run ./P1/roothair -mode root -length 0.2`. Short hairs give 1.63 times the phosphate of a bare root. Then run it with `-length 0.5 -hairs 98`. Say first if twice as many hairs take twice as much.
:::

## Does it show in the harvest?

A calculation is not a plant. If hairs matter for phosphate, a plant without hairs should do badly in poor soil and well in rich soil. Terence Bates and Jonathan Lynch found this pattern in the thale cress, *Arabidopsis thaliana* [@bates2000hairs]. For a crop there is a careful trial with barley.

::: evidence ev:p1-05-hairless-barley (Do hairs feed barley when phosphate is short?)
*Question.* Does barley give less grain without hairs, and is the lack of phosphate the reason?

*Method.* Lawrie Brown and co-workers grew barley in pots with a soil that is poor in phosphate. Some plants had no hairs, because one gene was changed. Others had short hairs of about \qty{0.5}{mm}. A third kind had hairs of \qty{0.7}{mm}. Each treatment had five pots [@brown2012hairs].

*Control.* The wild type with its usual hairs in the same soil, and all kinds again in the same soil with much phosphate added.

*Result.* In the poor soil, plants without hairs gave \qty{2.7}{g} of grain, those with short hairs \qty{4.1}{g} and the wild type \qty{4.4}{g}. With much phosphate the plants without hairs gave \qty{4.6}{g}, as much as the wild type with \qty{4.4}{g}.

*Rules out.* That a plant without hairs is weak in all respects. In rich soil it kept up.

*Open.* The plants with the longest hairs gave the *least* grain, \qty{2.3}{g} in poor soil and \qty{3.1}{g} in rich soil. The changed gene may do other harm. So the trial shows that some hairs are better than none, and not that longer is always better.
:::

In Mozambique the common bean was tested in a poor field. Beans with long hairs made 89 percent more shoot than their sisters with short ones. Beans with shallow roots gained 58 percent, for phosphate lies near the surface. Beans with both gained 298 percent, far more than the two gains added up [@miguel2015].

And water? The trials do not agree. Maize without hairs took up water as well as maize with hairs in one study [@cai2021hairs]. In dry fields in Scotland hairy barley suffered less [@marin2021]. A third study saw hairs shrink when the soil dries, so that they lose touch with the grains [@duddek2023]. This question is open.

Hairs have another effect that you felt in your hand at the start of the chapter. They hold the soil. A cress plant pulled out of a pot brings a sleeve of grains with it, and only the bald tip is clean.

::: check chk:p1-05-fur-or-mould
Name two signs by which you can tell a fur of root hairs from mould, without a microscope.
:::

::: check chk:p1-05-nitrate-hairs
Nitrate does not stick to the grains, and it moves through soil far faster than phosphate. Do you expect hairs to help more with nitrate or with phosphate? Give the reason in one sentence.
:::
