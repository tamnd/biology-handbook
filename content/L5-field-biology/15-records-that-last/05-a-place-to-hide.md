---
title: A place to hide
---

In 2002 a newt from streams in the north of Laos got its scientific name: the Lao newt, *Laotriton laoensis*. The paper told where the animal lives, as a good paper does. Collectors read it too. They found the newts and sold them abroad, for more than 200 US dollars each in Japan and in Europe [@chunco2013].

A later paper on the newt rounded its coordinates to the nearest minute, and said why [@chunco2013].

## Which places to hide

Most records need no hiding. Ask three questions.

1. *Could somebody take it, or trample it?* Think of orchids, turtles, cage birds, rare beetles.
2. *Does it stay in one place?* A nest, a den and a tree cannot move away.
3. *Is it a private place?* A record from a garden shows where somebody lives.

If one answer is yes, show the place blurred. If you are not sure, blur first and ask a local nature group or office. A place can be opened later. It cannot be called back.

*Your own home counts.* Move the point to the middle of the town, and make the radius wide enough to hold your home. If you are under 13, let an adult send the record.

## Three ways to show one place

In @fig:l5-15-hidden-place the same animal sits in the same wood three times.

::: figure fig:l5-15-hidden-place {fig=l5-15-hidden-place width=1 alt="Three copies of one drawn map with a river, a road and a wood. (a) Exact: a red point in the wood, 25 m. (b) Hidden by a platform: the edge of the map is the cell, and a black point lies far from the true place, at a random spot in the cell. (c) Rounded: a black point on a crossing of a grid, with a large circle of 8 km that holds the true place."}
One place shown in three ways. The map and its animal are invented. The true place is drawn as an open red ring in (b) and (c), and a reader of the record would not see it.
:::

*Exact.* This copy stays in your notebook.

*Blurred by a platform.* On iNaturalist the place of a species at risk is hidden by the program. The public then sees a random point in a cell with sides of 0.2 degrees, and the distance from corner to corner stands as the error. The exact date is hidden too [@inaturalistgeoprivacy]. Only people whom you trust can see the true place.

*Rounded by you.* You round the coordinates to a coarser grid, and you write a radius that still holds the true place.

::: example ex:l5-15-blur-cell (How large is the cell?)
*Its height.* One degree of latitude is \qty{111}{km}, so $0.2 \times 111 = 22.2$, in kilometres.

*Its width.* A degree of longitude shrinks toward the poles by the cosine of the latitude. At Ho Chi Minh City, 10.8 degrees north: $22.2 \times 0.98 = 21.8$. At Bristol, 51.5 degrees north: $22.2 \times 0.62 = 13.8$.

*Its area.* $22.2 \times 21.8 = 484$ and $22.2 \times 13.8 = 306$, in square kilometres.

*What it means.* A hidden point can lie more than twenty kilometres from the animal.
:::

## Blur it honestly

A hidden place is honest only if the record says so. The guide of GBIF for sensitive species gives the rules [@chapman2020sensitive]. In our words:

1. Keep the exact place in your notebook, and never change it there.
2. Decide how coarse the public copy shall be. The guide gives steps of 0.1, 0.01 and 0.001 degrees, about 10 km, 1 km and 100 m. For the most sensitive species it says to publish no place at all.
3. Round to the grid. Do not add an invented shift: the guide advises against a random one.
4. Write a radius that reaches from the rounded point to the true place wherever it may be in its cell.
5. Write beside it: "place rounded to 0.1 degrees to protect the species".
6. Look at the rest. The file of a picture may hold the point, and a comment may say "behind the temple".

::: example ex:l5-15-honest-radius (The radius of a rounded point)
You round to 0.1 degrees at 10.8 degrees north. How wide must the circle be?

*Half a cell to the north or south.* $0.05 \times 111 = 5.55$, in kilometres.

*Half a cell to the east or west.* $5.55 \times 0.98 = 5.44$.

*To the corner, by Pythagoras.* $\sqrt{5.55^2 + 5.44^2} = 7.8$.

*What it means.* Write \qty{8}{km}, rounded up. With \qty{25}{m} you would tell a lie that a program believes.
:::

::: principle prin:l5-15-blur-honestly (Blur the copy, not the record) {scope="records of species or places that could be harmed when their place is known" evidence=ev:l5-15-hidden-points lean="none: a rule of method in words"}
Keep the exact place where only trusted people can read it. Make the public copy coarser, and say in it that you did, how, and how wide the error is now.
:::

::: evidence ev:l5-15-hidden-points (What do hidden points do to a map?)
*Question.* Do hidden places spoil the maps that scientists draw from open records, and do scientists notice?

*Method.* A team in South Korea took three endangered species, a frog, a turtle and a lizard. They compared the hidden places on iNaturalist with the true ones, and drew maps of where each species could live from both. Then they read 705 papers on where species live [@koo2025].

*Control.* The maps from the true places, drawn in the same way.

*Result.* The hidden points lay on average 10.3, 13.0 and 12.5 kilometres from the true places, and some lay in the sea. The maps drawn from them differed from the maps drawn from the true places. Of the 705 papers, 170 had used records with hidden places to draw such maps. Only 4 of these 170 had noticed it and left them out.

*Rules out.* That a mark in the record is enough by itself.

*Open.* How wrong the maps of the other 166 papers are.
:::

So the person who hides a place must say so, and the person who draws a map must look at the radius.

Hiding has a price for the animal as well. An office that sees only a cell of 484 square kilometres cannot save one pond. So the exact place should reach somebody who guards it, such as a nature office or a museum.

::: check chk:l5-15-hide-or-show
Show, blur or keep to yourself? (1) Tree sparrows on the wire at Corner 1. (2) An owl that sleeps each day in the same tree of a city park. (3) A wild orchid in flower beside a path. (4) A gecko on your bedroom wall.
:::

## Ten minutes: hide a place

Take the page of an ordinary thing in a public place: a street tree, a snail on a bund, a robin in a park. Pretend that it is rare. Round its place to 0.01 degrees, find the radius, and write the sentence that says what you did. Can a friend still guess the place?

Do this at a table, and not with a real nest, den or rare plant. If you go out to look, stay on the path, off the road and away from water, turn back at thunder, and check for ticks.
