---
title: A diary in wood
---

A spruce lies sawn at the side of a forest road. On the cut you see pale band, dark line, pale band, dark line, out to the bark. You can put your finger on the year in which you were born.

## Pale wood, dark wood

In the north the cambium rests in winter. In spring, when new leaves need water, it makes wide pipes with thin walls. This wood looks pale. In late summer it makes narrow cells with thick walls, and the wood looks dark. Then it stops. The next spring begins again with wide cells, right beside the narrow ones of the autumn before. That sharp step is the line that you see.

::: definition def:p1-06-growth-ring (Growth ring) {lean="none: a term of anatomy"}
A **growth ring** is the layer of wood that the cambium makes in one period of growth, from one rest to the next.
:::

The definition does not say "in one year". You will see why. @fig:p1-06-trunk-wedge shows the rings with everything round them.

::: figure fig:p1-06-trunk-wedge {fig=p1-06-trunk-wedge width=1 alt="A wedge cut from a trunk like a slice of cake. From the middle outwards: dark heartwood with five rings, pale sapwood with four rings, a thin line for the cambium, a narrow pale inner bark, and a rough dark outer bark. In each ring a wide pale band is followed by a narrow dark line. Fine lines run outwards: the rays."}
A slice from a made-up trunk with nine rings. The bark is drawn too thick. Rays are bands of living cells that run from the bark inwards.
:::

The pale outer wood is the **sapwood**. Its pipes carry water, and there are living cells between them, which store starch. The darker middle of many trees is the **heartwood**. Its pipes are closed, its living cells have died, and resins and other substances in it slow down fungi [@halibretexts]. As a trunk grows outwards, the inner sapwood turns to heartwood. So water does not rise through the whole trunk. In most trees it rises in the outer rings.

The thickness of a ring tells how much the cambium did in that season. A dry summer, a cold spring, caterpillars on the leaves or a neighbour's shade give a thin ring. But a thin ring round a thick trunk can hold more wood than a wide ring round a thin one.

::: proposition prop:p1-06-ring-area (The area of the rings)
Let a trunk be round and grow from its centre, and let each ring have the same width $w > 0$. Then ring $k$, counted from the middle, has the area
$$ A_k = (2k - 1)\, \pi w^2, $$
which is $2k - 1$ times the area of the first ring. All $k$ rings together have the area $k^2 \pi w^2$, which is $k^2$ times that of the first.
:::

::: proof
After $k$ rings the trunk is a circle with radius $kw$, and its area is $\pi (kw)^2 = k^2 \pi w^2$. This is the second claim. Ring $k$ is what this circle has more than the circle after $k - 1$ rings:
$$ A_k = \pi (kw)^2 - \pi ((k-1)w)^2 = \pi w^2 \left( k^2 - (k-1)^2 \right). $$
Since $(k-1)^2 = k^2 - 2k + 1$, the bracket is $2k - 1$. For $k = 1$ this gives $\pi w^2$, the area of the first ring.
:::

::: example ex:p1-06-ring-twenty (The twentieth ring)
Each ring is \qty{5}{mm} wide. The first is a disc with the area $3.14 \times 5^2 = 78.5$ square millimetres.

*Ring 20* has $2 \times 20 - 1 = 39$ times this area: $39 \times 78.5 = 3061.5$ square millimetres, or about \qty{31}{cm^2}. It is as wide as the first ring, and it holds 39 times as much wood in each slice.

*The other way.* A tree that makes the same area of wood each year has a radius of $5 \times \sqrt{20} = 22.4$ millimetres after 20 years and $5 \times \sqrt{19} = 21.8$ after 19. Ring 20 is only 0.6 millimetres wide.
:::

So rings that get narrower outwards do not by themselves mean that a tree is failing.

## Matching the diaries

One tree can lose a year. In a hard summer the cambium may make no wood on one side of the trunk. In another year a frost gives a false line. How can a wood scientist be sure of a year 500 years back?

By comparing trees. The trees of a valley share their weather. So they share the order of thick and thin rings, as two diaries kept in one town tell of the same storm. @fig:p1-06-matching-rings shows how two cores are laid side by side.

::: figure fig:p1-06-matching-rings {fig=p1-06-matching-rings width=1 alt="Panel a: two bars of wood with rings, one above the other. The upper one, from a living tree, covers the years 1 to 20 before today. The lower one is an old beam with 20 rings. Dashed lines join three thin rings that appear in both, so the beam ends 9 years before today. Panel b: the ring widths of both as two lines on one axis of years. In the shared years they rise and fall together."}
Matching two pieces of wood, with made-up numbers. (a) The living tree and an old beam share a pattern of thin rings. (b) The same ring widths as curves, after the beam was moved to its place. The shared years are 12 rings long.
:::

If a ring is missing in one tree, all rings before it stand one place off from the others, and the mistake shows. This is called *cross-dating*. It leads back beyond the oldest living tree, from stump to roof beam to a log in a bog.

## A drought at Angkor

::: evidence ev:p1-06-angkor-rings (What do the rings of a mountain tree say about a city?)
*Question.* Was there a long drought in the region when the city of Angkor in Cambodia declined, in the fourteenth and fifteenth centuries?

*Method.* Brendan Buckley and co-workers, among them scientists from Viet Nam, took thin cores from *pơ mu* trees, *Chamaecyparis hodginsii* (also *Fokienia hodginsii*), at two sites in Bidoup Núi Bà National Park. The rings reach from 1030 to 2008 [@buckley2010].

*Control.* They matched three or more cores of each tree, the trees and the two sites. Then they compared the rings with measured drought in the years for which there are instruments.

*Result.* The rings explained nearly 35 percent of the ups and downs of the measured drought. For earlier years they show the longest drought in the middle and late fourteenth century, and a shorter hard one in the early fifteenth. The driest year of all was 1403.

*Rules out.* That the climate of the region was even in the time when the city declined.

*Open.* About 65 percent of the ups and downs come from something else. And a drought at the time of a decline is not yet its cause.
:::

The trees stand on mountains more than 500 km from Angkor, and the same monsoon feeds both places.

## One ring, one year?

In the lowland tropics there is no winter. Do trees there make rings at all? Many do, if there is a dry season in which they rest or drop their leaves. Others make faint rings or none.

*Cedrela* is a genus of large trees of South America. Jessica Baker and co-workers dated single rings with radiocarbon. The bomb tests of the 1950s and 1960s put extra radiocarbon into the air for some years, so wood from those years carries a date stamp. In Bolivia, Ecuador and Venezuela the trees had made one ring a year. In Suriname they had made two, for there are two rainy seasons [@baker2017].

::: example ex:p1-06-two-rings-a-year (Half as old)
A *Cedrela* has 120 rings. In Bolivia it is about 120 years old. In Suriname it is about $120/2 = 60$ years old.

Its trunk has a radius of \qty{36}{cm}. The mean ring is $360/120 = 3$ millimetres wide in both. But in Suriname the tree grew $2 \times 3 = 6$ millimetres in each year, twice as fast. Whoever takes a ring for a year gets both the age and the speed of growth wrong by a factor of two.
:::

So a ring is a period of growth. That it lasts one year has to be tested for the place and the species.

::: check chk:p1-06-ring-ratio
All rings of a stump are \qty{4}{mm} wide. How many times the area of ring 1 has ring 8? Which share of the whole area of eight rings is ring 8?
:::
