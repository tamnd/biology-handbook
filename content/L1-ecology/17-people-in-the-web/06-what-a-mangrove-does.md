---
title: What a mangrove does for a village
---

At high tide in Zhanjiang Bay, in the south of China, small waves run over the mud towards the land. First they cross bare mud. Then they enter a stand of grey mangrove, low bushy trees whose breathing roots stick out of the mud like pencils. In May 2024 a team set three pressure gauges in one line, 80 m apart: one on the bare mud, one at the edge of the trees and one inside. Then they let the tide come in [@wei2025].

At the first gauge the mean wave was 15.6 cm high. After 80 m of bare mud it was 14.9 cm, and after 80 m of trees it was 5.6 cm. @fig:l1-17-mangrove-waves shows the line and the numbers.

The bare mud is the control here, and not a perfect one, because it lies further out, where the water is deeper. Two lines side by side, one with trees and one without, would be a better test.

::: figure fig:l1-17-mangrove-waves {fig=l1-17-mangrove-waves width=1 alt="Above, a cut through a shore: waves come from the left over bare mud, enter low mangroves with breathing roots, and get lower inside. Below, a graph of wave height in centimetres against distance in metres. Dots at 15.6 for minus 80, 14.9 for 0 and 5.6 for 80. A thin line joins the first two. From 0 a curve falls through 9.1 at 40 and 5.6 at 80, and goes on dashed to 3.4 at 120."}
Waves on the way through a mangrove. The dots are means of four tides [@wei2025]. The curve is a model through two of the dots, and the dashed part goes beyond what was measured. The trees above are a drawing and not to scale.
:::

## How a wave gets lower

Each metre of forest takes a part of the wave that reaches it. A tall wave pushes harder against stems and roots, and so it loses more. Let us say that each stretch of 40 m lets the same share through. Over 80 m the share is $5.6/14.9 = 0.376$. So two stretches of 40 m let through 0.613 each, because $0.613 \times 0.613 = 0.376$. Now fill the table by hand.

| Way through the trees, m | Wave height, cm | How to get it |
| --- | --- | --- |
| 0 | 14.9 | measured |
| 40 | 9.1 | $14.9 \times 0.613$ |
| 80 | 5.6 | $9.1 \times 0.613$, and measured |
| 120 | 3.4 | $5.6 \times 0.613$, a prediction |

The first 40 m take 5.8 cm off the wave, and the next 40 m take 3.5 cm. The same share each time is [[exponential-decay>]], which you know from drugs that leave the blood.

::: model mod:l1-17-waves (A wave that loses the same share on each metre) {lean="none: a model fitted to two measured heights, not a statement of mathematics"}
Let $H_0$ be the height of the wave at the edge of the forest and $x$ the way through the trees. Then

$$H(x) = H_0\,e^{-kx}.$$

Here $k$ is the share lost on each metre when that share is small. For Zhanjiang Bay it is $\ln(14.9/5.6)/80 = 0.0122$ per metre. *Limit:* at $x = 0$ the wave has its full height $H_0$, and with $k = 0$, no trees, it keeps it. *Left out:* the depth of the water, the breaking of waves, and trees that are bent or covered.
:::

::: example ex:l1-17-half-way (How much forest halves a wave?)
You look for the $x$ at which $H$ is half of $H_0$. That is $x = \ln 2/k$, and $0.693/0.0122 = 57$ m. So on this shore about 57 m of trees halve a small wave, and 114 m cut it to a quarter.
:::

The model says 3.4 cm at 120 m, and a gauge at that place would test it. Note that $k$ is not a constant of nature. The same team lists other shores, among them the delta of the Red River in Vietnam, with values from 0.001 to 0.012 per metre.

In a storm the waves are larger. A collection of measurements with waves of up to 1.44 m, some from the Mekong delta, found that forests in water still took 35 percent off within three wavelengths. When the trees were nearly under water the loss was only 2 to 3 percent [@hu2025].

## Did it save lives?

In October 1999 a great cyclone struck the coast of Odisha, in India. Saudamini Das and Jeffrey Vincent asked whether villages with more mangrove between them and the sea lost fewer people [@das2009].

They compared 409 villages of one district, in which 256 people had died. A plain comparison would mislead. Villages behind wide mangroves may lie farther from the sea, or have better roads. So the analysis held such things equal: the distances to the coast, to rivers and to a road, the height of the flood, and the number of people, their schooling and their work. It also held equal how wide the mangrove had been in 1944, before most of it was cut.

Villages with wider mangroves had fewer deaths. The authors worked out that without any trees, a village within 10 km of the sea would have lost 1.72 more people on average. This rests on one storm, and it is a comparison and not an experiment, so something that nobody wrote down could still differ. The early warning, which let people leave in time, seems to have saved more: about 5.8 people in each such village, by a less direct reckoning. A forest does not replace a warning.

::: definition def:l1-17-service (Ecosystem service) {lean="none: a definition of life science with no formal content"}
An **ecosystem service** is something that living things and their surroundings do and that people benefit from.
:::

Some services are goods, such as fish and wood. Some keep a thing within limits: trees that lower waves, insects that carry pollen, enemies that eat pests. Some have to do with meaning, such as a holy grove or a place to walk. One forest often gives several. The restored mangroves of Cần Giờ near Ho Chi Minh City also hold about 910 tonnes of carbon in each hectare, most of it below the ground [@dung2016].

## What the word leaves out

The word looks at nature from where people stand. The mangrove does not serve anybody. It grows, and waves lose energy on its roots. A service is an effect plus a person who gains from it. If the village moves away, the wave is lowered as before and the service is gone.

So three questions belong to each claim about a service. Who gains, and who pays? A mangrove that shelters a village may stand where a family wanted to raise shrimp. Compared with what? A wall lowers waves too, at another price. And what falls outside? The same forest breeds mosquitoes. A rare snail that is of no use to anyone provides no service, and this is no reason to say that it does not matter. To care for a living thing for its own sake is another argument, and ecology cannot refute it.

::: check chk:l1-17-one-more-stretch
Use the share 0.613 for each 40 m. A wave of 20 cm reaches the trees. How high is it after 80 m and after 120 m?
:::

::: check chk:l1-17-service-or-not
Which of these is an ecosystem service, and for whom? (a) Spiders eat planthoppers in a rice field. (b) A fungus rots a dead tree in a forest that nobody visits. (c) Street trees shade a bus stop.
:::
