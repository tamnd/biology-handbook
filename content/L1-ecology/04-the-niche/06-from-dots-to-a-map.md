---
title: From dots to a map
---

A drawer in a museum holds a frog in a jar. On the label stand a name, a date and a place. A database holds thousands of such lines, from other drawers and other years. Can they tell you where else on the island you should look for this frog? They can give you a first guess, by a trip through the two spaces of @sec:a-space-with-many-axes.

## A small island, by hand

In this example with made-up numbers an island has twelve squares, and you know the climate of each. A frog has been recorded in four of them.

| Square | Coldest month (°C) | Rain in a year (mm) | Frog recorded? |
| --- | --- | --- | --- |
| A | 18 | 2,600 | yes |
| B | 14 | 2,800 | |
| C | 16 | 1,800 | yes |
| D | 20 | 1,100 | |
| E | 20 | 2,400 | yes |
| F | 11 | 3,000 | |
| G | 13 | 1,900 | |
| H | 21 | 900 | |
| I | 22 | 2,000 | yes |
| J | 19 | 2,200 | |
| K | 20 | 1,500 | |
| L | 23 | 1,000 | |

In the four squares with a frog the coldest month goes from 16 to 22 °C, and the rain from 1,800 to 2,600 mm. Go through the other eight squares. Which of them lie inside both ranges? You should find one, square J. It is worth a walk in the rain with a lamp. @fig:l1-04-dots-to-map shows the same steps as pictures.

::: mechanism mech:l1-04-envelope (How records become a map of suitable climate)
1. Records. Mark each place where the species was seen and named. No mark means only that there is no record.
2. Look up. Read the climate of each marked place from a climate map. Each dot on the map becomes a point in the space of conditions.
3. Draw a shape. Put a line round the points. The simplest line is a box from the lowest to the highest value on each axis.
4. Go back. Shade each place on the map whose climate lies inside the shape. Some shaded places have no record.

::: figure fig:l1-04-dots-to-map {fig=l1-04-dots-to-map width=1 alt="Four panels. Panel a, records: an island of twelve squares in three rows of four, with dots in squares A, C, E and I. Panel b, climate at the dots: a graph with the coldest month and the rain as axes and four filled points. Panel c, a box: the same graph with a dashed box around the four points and eight hollow points for the other squares; one of them, J, lies in the box. Panel d, back to the map: the squares A, C, E, I and J are shaded, and J carries a question mark."}
Four steps from dots to a map, for a made-up frog on a made-up island. The climate of square J lies in the box, though it has no record.
:::
:::

The first computer program of this kind, BIOCLIM, came out in 1984 [@booth2014]. Newer programs use better shapes than a box and let the axes act together. They are called [[species-distribution-model>]]s, and Volume L8 builds them. The four steps have stayed the same.

::: model mod:l1-04-envelope (The climate box) {lean="none: a rule for drawing a map from records, with assumptions that only data can test"}
*Rule.* For each axis take the lowest and the highest value at the places with records. A place counts as suitable when it lies between these two values on each axis.

*Assumptions.* The records are correct. They come from all kinds of places where the species lives. The chosen axes are the ones that matter. The species has reached all places that suit it.

*Where it fails.* The box shows a part of the realised niche, as far as records show it. It has square corners, where @sec:a-space-with-many-axes found the errors. One wrong record can stretch it.
:::

::: example ex:l1-04-one-record (How much hangs on one record?)
Suppose that the label of the frog from I was read as L, with 23 °C and 1,000 mm. With A, C, E and L the box goes from 16 to 23 °C and from 1,000 to 2,600 mm. Now D, I, J and K lie inside too. One wrong label has taken the map from five squares to eight.

*Limit to check.* With a single record the box has no width, and only squares with the same climate would be shaded.
:::

## Can a map be tested?

A map of suitable places is a guess, and a guess must be able to fail. The best test is to go to shaded places and to white ones, and to see whether the species turns up more often in the shaded ones. Another test uses time. If the climate moves, a species that follows its niche should move with it.

Between 1911 and 1929 Joseph Grinnell and co-workers recorded the birds at many sites in the mountains of the Sierra Nevada. Between 2003 and 2008 other teams went back to 82 of them [@tingley2009].

::: evidence ev:l1-04-birds-move (Do birds follow their niche when the climate changes?)
*Question.* The climate of the sites changed between the two surveys. They became warmer by 0.8 °C on average. Did the birds change their places in the direction of the climate that they had lived in before?

*Method.* Morgan Tingley and co-workers took 53 species [@tingley2009]. For each species they asked whether the sites that it had gained and lost brought it nearer to the middle of its niche, once for temperature and once for rain and snow.

*Observation.* There is no control. The comparison is between two times at the same sites. The authors corrected for birds that are present and overlooked.

*Result.* Of the 53 species, 13 followed temperature only, 21 followed rain and snow only, 14 followed both and 5 followed neither. So 48 of 53 followed at least one of the two. One of the five that followed neither was the California thrasher, though it was found at few of the sites.

*Rules out.* It is hard to square with the idea that these birds stay where they are whatever the climate does.

*Open.* Two axes give each species two chances to agree. Food, fire and forests changed in the same century.
:::

Is 48 of 53 much? Ask what tossing a coin would give. A bird that moves at random moves in the right direction in half of the cases. It misses both axes with a chance of $0.5 \times 0.5 = 0.25$. So about 40 of 53 would follow at least one axis by luck. The 48 are more than 40, but less impressive than "91 percent" sounds. This count is ours and not from the paper. Take a habit from it: before you admire a share, work out the share that luck would give.

Maps like these are also used to guess where species can live in fifty years. This is their most difficult use, because some climates to come exist in no place today. The moving of ranges, called [[range-shift>]], comes back in Chapter 17, People in the web.

::: check chk:l1-04-j-is-empty
You visit square J five times at night and find no frog. Give four different reasons. Which one can you make less likely by going again?
:::
