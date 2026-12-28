---
title: How sure is the point?
---

An stands under the lamp of Corner 1 and opens the map of a phone. A blue dot sits in the middle of the street, where An is not. Round the dot lies a pale circle. An walks round the block and comes back to the same stone. The dot is now on a roof.

## What the phone knows

A phone listens to satellites that say where they are and what time it is. From the travel times of at least four signals it works out its own place [@chapman2020]. Trees weaken the signals. Walls throw them back, and a signal that comes by a detour puts the phone somewhere else.

The circle is the phone's own guess of its error. Android phones define it with care: the chance that the true place lies inside is 68 in 100 [@androidlocation]. So about one time in three you are outside. A standard guide advises you to at least double the number that a device shows [@chapman2020].

## How it was tested

The agency behind the American satellites says that phones are typically within \qty{4.9}{m} under open sky, and worse near buildings, bridges and trees [@gpsgov]. How much worse?

::: evidence ev:l5-04-six-points (Twenty visits to six points)
*Question.* How far from the truth is a phone in a town with trees and tall buildings?

*Method.* Krista Merry and Pete Bettinger took one phone, an iPhone 6, to six points in Athens, Georgia. Surveyors had measured these points before. In each of eight periods the phone came to each point twenty times and gave one position with and one without wireless networks [@merry2019].

*Control.* The surveyed place is the truth against which each position is held, and one phone was used at all points.

*Result.* The root mean square error is a mean miss in which large misses weigh more. Over all points it was 7 to \qty{13}{m}. At the two most open points it was 2.4 to \qty{6.3}{m}. At three points beside tall buildings or a large tree it was 7.4 to \qty{18.9}{m}. Single misses ran from \qty{0.05}{m} to \qty{99.7}{m}. At some points most of the misses had the same direction.

*Rules out.* It rules out one error for all places. It also rules out that many readings always help: a mean keeps a miss that always leans to one side.

*Open.* It was one phone of 2014 in one town. We found no test of newer phones at these points.
:::

This answers the second question that you predicted: about ten metres, and sometimes far more.

## Ten readings and a circle

In @fig:l5-04-ten-readings one reading (a) looks sure of itself. Ten readings (b) show the scatter. In (c) An marks the mean and draws a circle that is wide enough.

::: figure fig:l5-04-ten-readings {fig=l5-04-ten-readings width=1 alt="Three panels at one scale. (a) One point in a pale circle of 5 metres. (b) Ten points in a loose cloud. (c) A red cross at the mean of the ten, a red circle of 10 metres round it, and an open square, the true place, inside the circle but not at its middle."}
One place, ten readings, an example with made-up numbers. The open square in (c) is the true place, which you would not know.
:::

::: example ex:l5-04-mean-of-ten (The mean and the scatter)
The ten points lie 3, 5, 2, 7, −2, 4, 6, 1, 9 and 5 metres east of the true stone. The sum is 40, so the mean is $40 / 10 = 4$ metres too far east. To the north the ten values are 2, −1, 6, 3, 1, −4, 5, −2, 1 and 9. The sum is 20, and the mean is $20 / 10 = 2$ metres too far north.

So the mean misses the stone by $\sqrt{4^2 + 2^2} = 4.5$ metres. The scatter tells you how well the readings agree. It does not tell you that they all lean to the east, perhaps because of a wall in the west.
:::

::: definition def:l5-04-coordinate-uncertainty (Coordinate uncertainty) {lean="none: a definition in words; no formal statement is made"}
The **coordinate uncertainty** of a record is a distance in metres that stands beside its point. It is the radius of a circle round the point that is wide enough to hold the whole place that the record is about.
:::

The circle has to cover everything that could put the true place away from your point. Add up three parts.

1. *The device.* Take twice the radius that the phone shows, or more between tall houses.
2. *The size of the place.* You sat on the bench and watched a lamp \qty{5}{m} away, or you walked \qty{200}{m} of path. The animal was somewhere there.
3. *The map.* When you put the point with a finger, add the width of the finger on the ground.

::: example ex:l5-04-write-the-radius (Which number do you write?)
The phone shows a circle of \qty{8}{m}. You watched moths at a lamp \qty{5}{m} from you. The uncertainty is $2 \times 8 + 5 = 21$ metres. Round up and write \qty{25}{m}. For a friend with no signal, who put a thumb on a map, the thumb covered \qty{8}{mm} at a scale of 1 to 25,000, which is $8 \times 25000 / 1000 = 200$ metres.
:::

A radius of \qty{200}{m} is no shame. It answers "which park?" and not "which bank of the pond?"

## Which zero line? The datum

Visitors stand with one foot on each side of the old brass line of Greenwich. Their phones show no zero there: the zero of the satellites lies about \qty{102}{m} further east [@wikireferencemeridian]. A *datum* is the agreed shape of the Earth with its zero lines, and there are many of them. Phones use the one called WGS84. Old paper maps often use another, and the same two numbers can then mean places that differ by some metres or, at worst, by \qty{5359}{m} [@chapman2020]. So write "WGS84" once at the front of the notebook, and copy the name of the datum from each paper map.

## Digits that nobody measured

A phone may give 21.028889, 105.852500. The sixth decimal is the width of a hand, and the phone was wrong by ten metres. Such digits are *false precision*: they claim more than the measurement holds.

Do not cut the digits hard, though, for rounding moves the point. Keep five decimals, and let the radius speak.

The worst case is a point with no radius. Somebody types "Hải Phòng" for an old specimen, and a program puts the point at the middle of the town, with six decimals. The plant grew ten kilometres away. The point is not false if the radius reaches from the middle to the furthest edge of the town.

This happens often. In March 2021 about 104 million museum specimens in a world database had coordinates, and about 33 million of these had an uncertainty [@marcer2022]. That is $33 / 104 = 0.32$, not even one in three.

A careful radius is part of a [[biological-record>]], and Chapter 15, Records that last, uses it. That chapter also tells when a place must be hidden on purpose, for the sake of a rare plant or animal.

::: lab lab:l5-04-where-am-i (Where am I?) {kind=home kit=phone hazard=1 minutes=40 days=2 replicates=10 people=none control="the same phone at a second point under open sky, ten readings on the same day"}
*Question.* How far apart are ten readings of one point, and does the circle of the phone tell the truth?

*Your prediction.* Write the distance between the two readings that lie furthest apart, beside a house or under a tree and in the open. Write how many of ten readings will lie inside the circle.

::: safety
Choose two public points where you can stand still: no road, no edge of a platform, a roof or water. Do not look at the phone while you walk. Go by day, and with an adult if you are a child. Stop in a storm and in great heat, and take water and a hat. Look for dogs that run free, and in grass for snakes and ticks. Cover arms and legs against mosquitoes. Do not use your home, your school or the home of a friend as a point.
:::

*You need.* A phone program that shows latitude and longitude with five decimals, a pencil, a notebook, and a chalk mark for the point.

*Three places to choose from.* Tropical city: the gate of a market and the middle of a square. Rice field: a pump house on a public path and the open path \qty{100}{m} away. Temperate garden: under a large tree in a park and on the lawn beside it.

*Steps.*

1. Stand at the first point, hold the phone level, and wait for one minute.
2. Write the time, latitude, longitude and the radius that the program shows.
3. Close the program, walk \qty{30}{m} away, come back to the mark, and open it again. This makes the next reading a new one.
4. Go on until you have five readings. Do the same at the second point.
5. Come back on another day at another hour, and take five more at each point.

*From readings to an answer.* Take the mean latitude and the mean longitude of the ten. Subtract the mean from each reading. One step of the fifth decimal is \qty{1.1}{m} to the north. To the east it is \qty{1.1}{m} times the cosine of your latitude. For each reading, $d = \sqrt{x^2 + y^2}$ is its distance from the mean, with $x$ the metres east and $y$ the metres north.

| Reading (made-up numbers) | East of the mean, m | North of the mean, m | Distance, m | Radius shown, m |
| --- | --- | --- | --- | --- |
| 1 | −1 | 0 | 1.0 | 5 |
| 2 | 1 | −3 | 3.2 | 5 |
| 3 | −2 | 4 | 4.5 | 6 |
| 4 | 3 | 1 | 3.2 | 5 |
| 5 | −6 | −1 | 6.1 | 5 |
| 6 | 0 | −6 | 6.0 | 5 |
| 7 | 2 | 3 | 3.6 | 6 |
| 8 | −3 | −4 | 5.0 | 5 |
| 9 | 5 | −1 | 5.1 | 6 |
| 10 | 1 | 7 | 7.1 | 6 |

Here seven of ten distances are no larger than the radius beside them. Readings 5, 6 and 10 are larger. That is close to 68 in 100. Then draw the cloud on squared paper, one square for one metre. Write the uncertainty: the largest distance, or twice the usual radius if that is more.

*What could be wrong.* The scatter is measured from the mean and not from the truth. If your point is a mark that a good map shows, such as the corner of a bridge, compare the mean with the map, too. The map has its own error.

*Leave the place as it was.* Wipe the chalk away, and stay on paths.

*Two versions.* The private version stays in the notebook. Share only public points. Under 13 years, keep it private, and never send where you live.

*Next.* Try two phones side by side, or the open point at noon and at dusk.
:::

::: check chk:l5-04-circle
The phone shows a circle of \qty{10}{m} at a place between tall houses. Is the true place inside? What do you write in the notebook for a tree under which you stand, with a crown of \qty{4}{m} radius?
:::

::: check chk:l5-04-six-decimals
Two records of one species: (a) 21.028889, 105.852500, no radius, found in a book of 1930 that says "Hà Nội". (b) 21.03, 105.85, radius \qty{800}{m}, with a map. Which one can you use to ask whether the species lived near the lake?
:::
