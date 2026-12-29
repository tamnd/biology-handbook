---
title: What normal means
---

Take your temperature at six in the morning, and again at six in the evening. You are well, you ate and slept as usual, and you used the same thermometer. The two numbers differ by about half a degree. Which one is right?

## The body at six and at six

In 1992 Philip Mackowiak and co-workers published 700 readings of 148 healthy adults between 18 and 40 years, 122 of them men. They put the thermometer under the tongue at fixed hours [@mackowiak1992]. For each hour the table gives the mean and the range in which the middle 90 percent of the readings lay.

| Time of day | Readings | Mean | Middle 90 percent |
| --- | --- | --- | --- |
| 6 in the morning | 19 | 36.4 °C | 36.0 to 37.1 °C |
| 8 in the morning | 144 | 36.5 °C | 35.7 to 37.2 °C |
| noon | 41 | 36.8 °C | 36.1 to 37.4 °C |
| 4 in the afternoon | 157 | 36.9 °C | 36.3 to 37.4 °C |
| 6 in the evening | 57 | 36.9 °C | 36.3 to 37.6 °C |
| midnight | 282 | 36.8 °C | 36.1 to 37.3 °C |

The mean of all readings was 36.8 °C. The famous 37.0 °C was read in 8 of 100 cases. So a day has a slope of about half a degree in it.

Where does the slope come from? By day we walk, eat and work, and that makes heat. If this were all, a person who stays in bed all day should have a flat line. @fig:a2-02-day shows what such people have.

::: evidence ev:a2-02-day-in-bed (Does the temperature rise by day because we move?)
*Question.* Is the daily rise the heat of our movement?

*Method.* Stefan Mendt and co-workers followed healthy men who lay in bed for weeks, with the head a little lower than the feet. Such studies stand in for a stay in space. A thin sensor in the rectum took the temperature each minute for a day and a night, on the seventh and on the forty-ninth day [@mendt2021]. The data are open. We took the mean of 16 men for each hour.

*Control.* Each man is his own control: the same body, the same bed, by day and by night. No exercise was done on the days of the record.

*Result.* On day 7 the mean was lowest between 4 and 5 in the morning, at \qty{36.32}{°C}, and highest between 5 and 6 in the evening, at \qty{37.24}{°C}. That is a swing of 0.92 °C. On day 49 the swing was 0.85 °C.

*Rules out.* Walking about cannot be the cause of the whole swing, because nobody walked.

*Open.* Lamps, meals and sleep still followed the clock. So this study does not show that the body makes the rhythm by itself. Volume A13 has the experiments without a clock. The 16 were men with a mean age of about 30 years.
:::

::: figure fig:a2-02-day {fig=a2-02-day width=1 alt="A graph of core temperature from 36.0 to 37.6 degrees against the hour of the day from midnight to midnight. A curve with points for each hour falls from 36.8 at midnight to 36.3 between 4 and 5 in the morning, climbs until the evening to 37.2 and falls again after 10 in the evening. A pale band above and below shows the spread between the men. A grey strip marks the time with the lights off, from 11 in the evening to 7 in the morning."}
Core temperature of 16 healthy men who stayed in bed, on the seventh day. Each point is the mean of one hour. The band is one standard deviation between the men on each side. Data: Mendt and others, CC BY, our own hourly means.
:::

A rhythm of about a day that the body itself keeps is a [[circadian-rhythm>]]. For our loop it means that the set point moves. So "near 37 °C" always needs the question: at what time?

## What the laboratory prints

You get a sheet with a result, and next to it stand two numbers. They often have the title "normal range". Where do they come from?

Somebody chose a group of people who count as healthy, by rules that were set before. At least 120 of them are measured in the same way. The results are put in order from the lowest to the highest. Then the lowest 2.5 percent and the highest 2.5 percent are cut off. The middle 95 percent stay, and their two ends are printed [@ozarda2016].

::: definition def:a2-02-reference-interval (Reference interval) {lean="none: a rule for how to make two numbers from a sample"}
A **reference interval** is the range between two limits that holds the middle 95 percent of the values in a described group of healthy people, measured in a described way.
:::

This name points to a group. It does not say that a value inside is good, or that a value outside is bad.

Now look at what the rule does. It cuts off 5 of 100 *healthy* people, because it was made in this way. So one healthy person in twenty lies outside, half of them below and half above (@fig:a2-02-reference-interval).

::: example ex:a2-02-make-an-interval (Make the limits for a temperature)
*Only the shape is assumed.* If the values are spread in the form of a bell, the middle 95 percent lie within 1.96 standard deviations of the mean (Volume F4). For all 700 readings the mean is $\mu = \qty{36.8}{°C}$ and the standard deviation is $\sigma = \qty{0.4}{K}$.

*The two limits.* They are
$$ T_1 = \mu - 1.96\,\sigma = \qty{36.0}{°C}, \qquad T_2 = \mu + 1.96\,\sigma = \qty{37.6}{°C}. $$

*What to see.* These readings mix all hours, so the interval is wide and not sharp for any one hour. In records of 35,488 patients the middle 95 percent lay between 35.7 and 37.3 °C [@obermeyer2017]. Other people, thermometers and hours give other limits.
:::

::: figure fig:a2-02-reference-interval {fig=a2-02-reference-interval width=1 alt="Left: a bell curve of body temperature from 35.6 to 38.0 degrees with its middle at 36.8. The area between 36.0 and 37.6 is pale and has the label 95 of 100. The two tails outside are coloured. Right: 40 small round heads in five rows of eight, 38 of them pale and 2 coloured, with the label 2 of 40 healthy people are outside."}
How a reference interval is made. Left: a bell curve with the mean 36.8 °C and the standard deviation 0.4 °C. The limits cut off 2.5 percent on each side. Right: 40 healthy people. On average, 2 of them lie outside.
:::

## Twenty tests on one healthy person

Now your second prediction. A laboratory measures 20 things in the blood of a healthy person. Each has its own interval.

::: example ex:a2-02-twenty-tests (One outside is what we expect)
*The number expected.* Each result has the chance $\alpha = 0.05$ to lie outside. In $n = 20$ results we expect $20 \times 0.05 = 1$ outside.

*The chance of at least one.* All 20 lie inside with the chance $0.95^{20}$, if the tests do not depend on each other. So at least one is outside with the chance
$$ P = 1 - (1 - \alpha)^{n} = 0.64. $$

*Say it aloud.* With 20 tests a healthy person has a clean sheet in about 36 of 100 cases. Real tests are linked: if one value is high, a related one is often high too. Then the chance is not exactly 0.64.
:::

So a mark on a sheet is a question and not an answer. A limit at which a doctor acts is another kind of number, a *decision limit*. It comes from studies of what happens to people with this value, and not from the spread among healthy people [@ozarda2016]. If a result on your sheet worries you, ask a doctor or a nurse. This book cannot tell you what it means for you.

## Compare a person with whom?

A reference interval belongs to its group. Many values differ between children and adults, or between women and men, and a laboratory then prints more than one interval. And each person has a level of their own. Adele Diamond and co-workers took 14 readings of each of 96 adults over two weeks. The means of the persons ran from 35.2 to 37.4 °C. Within one person the readings had a standard deviation of only \qty{0.32}{°C}, on average [@diamond2021]. So a value can lie inside the limits of the group and still be unusual for this person. To see it, you need to know what is usual for the person at the same hour.

This is why this book does not call a body "normal" or "abnormal". A *value* lies inside or outside an interval, and the interval comes from a named group.

::: check chk:a2-02-forty-pupils
A school class of 40 healthy pupils has its temperature taken at four in the afternoon, and the limits hold for this age and hour. How many pupils do you expect outside the limits? Is it a sign of illness if 3 are outside?
:::

Temperature is one value of one body. The same kind of loop works in a single cell, and its set points can shift in a whole people.
