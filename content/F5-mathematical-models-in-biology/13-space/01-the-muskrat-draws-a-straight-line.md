---
title: The muskrat draws a straight line
---

Take the map of @fig:f5-13-opening-plate and forget the towns. For each year there is one closed line, and inside it muskrats had been seen. What can you measure on such a map?

Not the number of animals. Nobody counted them. But you can measure the *area*. Ulbrich printed the map in a book on the muskrat in 1930, and in 2023 David Shanafelt drew it again as open data, so that a computer can add up the square kilometres [@shanafelt2023].

| Year | 1909 | 1911 | 1915 | 1920 | 1927 |
| --- | --- | --- | --- | --- | --- |
| Area in km² | 6,004 | 14,899 | 35,097 | 80,908 | 199,415 |

Does the area double again and again, as in Volume F1? From 1909 to 1911 it grew by a factor of 2.5, in two years. From 1920 to 1927 it grew by a factor of 2.5 again, but now it took seven years. So this is no doubling with a fixed time.

## From an area to a distance

In 1951 John Skellam tried another way of looking [@skellam1951]. Take the *square root* of the area. To see what that means, replace each ragged outline by a circle with the same area. The circle has the radius $R$:

$$ R = \sqrt{\frac{\text{area}}{\pi}}. $$

For 1909 this gives $\sqrt{6004/3.14} = 43.7$ kilometres.

| Year | 1909 | 1911 | 1915 | 1920 | 1927 |
| --- | --- | --- | --- | --- | --- |
| Radius $R$ in km | 43.7 | 68.9 | 105.7 | 160.5 | 251.9 |
| Kilometres in each year since the last column | | 12.6 | 9.2 | 11.0 | 13.1 |

The last row goes up and down a little, but it does not grow.

@fig:f5-13-radius has all the years. The points lie along a straight line.

::: figure fig:f5-13-radius {fig=f5-13-radius width=1 alt="Radius in kilometres against the year. Twelve filled dots rise from 4.5 km in 1905 to 251.9 km in 1927, close to a straight line named 11.3 km each year. Ten open dots, for 1916 to 1919 and 1921 to 1926, lie on the line or up to 20 km below it."}
The radius of a circle with the area of the range, for each year on the map. Filled dots: the whole border is on the map. Open dots: a part of the western border may be missing. The line was fitted to the filled dots. Areas worked out from the data of @shanafelt2023data.
:::

::: evidence ev:f5-13-muskrat-map (Does the range grow at a steady pace?)
*Question.* The muskrats became more and more numerous. Did the edge of their land move faster and faster too?

*Method.* On the map of each year from 1905 to 1927 (1906 is missing) the area inside the outline is measured and turned into a radius. The map of 1930 was scanned, laid over a modern map and drawn again [@shanafelt2023].

*Control.* There is no second Europe without muskrats. In place of a control, the sum is done twice: once with the twelve years that have a complete border, and once with all 22 years. The slopes are 11.3 and 10.8 kilometres a year.

*Result.* The points lie along a straight line. None of the twelve is more than 7 kilometres away from it, and the line reaches zero in 1905, the year of the escape.

*Rules out.* An edge that moves faster and faster, in step with the number of animals. It would bend upwards.

*Open.* The outlines depend on who looked where. Other ways of measuring the spread give other speeds.
:::

::: example ex:f5-13-a-year-not-used (Ask the line about a year)
What does the line say for 1913? It starts at 1905.2, so 1913 is 7.8 years later:
$$ R = \qty{11.3}{km/yr} \times \qty{7.8}{yr} = \qty{88}{km}. $$
The map gives an area of 25,030 square kilometres and so a radius of 89.3 kilometres.
:::

## What needs an explanation

In 1927 there were far more muskrats than in 1909. Why did all these extra animals not push the edge outwards faster?

A muskrat in our story does two things. It wanders, and it has young. Neither of them by itself can draw this line. So we look at each with the other one switched off, and then put them together.

::: check chk:f5-13-factor-of-area
A range grows by the same number of kilometres in each direction every year, and in year 5 it has an area of 10,000 square kilometres. It began as a point. Which area do you expect in year 10?
:::

::: check chk:f5-13-square-root
Two people plot the same map. One plots the area against the year, the other one the square root of the area. Which plot shows at one look whether the pace is steady, and what does the other plot look like?
:::
