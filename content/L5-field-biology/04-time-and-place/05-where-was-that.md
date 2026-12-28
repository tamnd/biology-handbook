---
title: Where was that?
---

"By the big tree near the school." There were three big trees, and the school has moved.

Words come first all the same. They work with an empty battery, and they catch the errors of a number. But they must be good words.

## The place in words

Write from large to small, and end at something that lasts: country, province, town, street or river, then a fixed mark with a distance and a direction. A bridge, a crossing or a church lasts. A parked car, a stall and even a tree do not.

"Vietnam, Hà Nội, Hoàn Kiếm Lake, east bank, \qty{40}{m} south of the red bridge, on the path." If a number beside it points into the sea, they know that the number is wrong.

## Scale and north

A map has a *scale*. On a map of 1 to 10,000, one centimetre is 10,000 centimetres on the ground, or \qty{100}{m}. On 1 to 50,000 it is \qty{500}{m}. The scale also sets how well you can point: a pencil dot of \qty{1}{mm} covers \qty{10}{m} of ground on the first map and \qty{50}{m} on the second.

On a phone look for the small bar in the corner. Zooming in makes the picture larger. It does not make your knowledge finer.

*North* is up on most maps. A compass needle points to magnetic north, which can differ from true north by some degrees and changes over the years [@chapman2020]. Write which north you used.

## Two numbers for each point

*Latitude* says how far north or south of the equator a point lies, from 0 to 90 degrees. *Longitude* says how far east or west of a zero line it lies, from 0 to 180 degrees. The zero line runs near Greenwich in London.

Older books divide a degree into 60 minutes and a minute into 60 seconds. Now most people write *decimal degrees*, one number with a point. South and west get a minus sign. Latitude comes first.

::: example ex:l5-04-to-decimal (From minutes to decimals)
An encyclopedia puts Hoàn Kiếm Lake in Hà Nội at 21° 01′ 44″ north [@wikihoankiem]. In decimal degrees this is $21 + 1/60 + 44/3600 = 21.0289$. Together with the longitude the point is 21.0289, 105.8525. Swap the two numbers, and you ask for a latitude of 105 degrees, which does not exist.
:::

## How far is one degree?

The way round the Earth over both poles is about \qty{40000}{km}, and it has 360 degrees. So one degree of latitude is about $40000 / 360 = 111$ kilometres, everywhere.

Longitude is different, as @fig:l5-04-degrees shows. All lines of longitude meet at the poles. At the equator two lines that differ by one degree are \qty{111}{km} apart. Further north they come together like the lines between the pieces of an orange. At the latitude of Hà Nội the gap is \qty{104}{km}, in London \qty{69}{km}, and at the pole nothing is left.

::: figure fig:l5-04-degrees {fig=l5-04-degrees width=1 alt="(a) A globe with two red meridians that meet at the pole. Red pieces between them grow shorter from the equator to the pole. (b) Bars for one degree of longitude in kilometres: 111 at 0 degrees, 104 at 21, Hà Nội, 69 at 51.5, London, 56 at 60, 29 at 75, 0 at 90. A dashed line at 111 is one degree of latitude."}
One degree of longitude shrinks towards the poles, and one degree of latitude hardly changes. The bars in (b) are worked out for the shape of the Earth that satellites use [@wikilongitude].
:::

The rule is short: take the \qty{111}{km} of the equator times the cosine of the latitude.

::: example ex:l5-04-thousandth (A thousandth of a degree in Hà Nội)
One degree of latitude is about \qty{111}{km}, or 111,000 metres. A thousandth of it is $111000 \times 0.001 = 111$ metres, a walk of a minute and a half. The latitude of Hà Nội is 21°, and its cosine is 0.934. So a thousandth of a degree of longitude there is $111 \times 0.934 = 104$ metres.

Now two points of a park. The second has a latitude that is larger by 0.003 and a longitude that is larger by 0.004. It lies $3 \times 111 = 333$ metres north and $4 \times 104 = 416$ metres east of the first. The straight way is $\sqrt{333^2 + 416^2} = 533$ metres.
:::

The table is for latitude, and near the equator also for longitude.

| Decimals | Example | One step of the last digit | About the size of |
| --- | --- | --- | --- |
| 1 | 21.0 | \qty{11}{km} | a town |
| 2 | 21.03 | \qty{1.1}{km} | a village |
| 3 | 21.029 | \qty{111}{m} | a block of houses |
| 4 | 21.0289 | \qty{11}{m} | a house |
| 5 | 21.02889 | \qty{1.1}{m} | a long step |
| 6 | 21.028889 | \qty{0.11}{m} | a hand |

**Ten minutes.** Choose a public place such as a bridge, a market gate or a station. Write it down in words, from large to small. Then find its two numbers on a map, and count how many decimals the map gives. Give the words to a friend without the numbers. Can they find the place?

::: check chk:l5-04-sea
A list of trees in Hà Nội has a point at 105.8525, 21.0289 and another at 21.0289, −105.8525. What went wrong in each?
:::

::: check chk:l5-04-walk-east
You walk east along one circle of latitude until the longitude has grown by 0.01. In which city is the walk longer, Hà Nội or London? How long is it in each?
:::
