---
title: Solutions
---

## Are you ready?

::: answer chk:f4-14-ready
1. Add all the measurements and divide by how many there are.
2. The standard deviation tells you how far the measurements spread around their mean. You take each value's deviation from the mean, square it, add the squares, divide by one less than the count, and take the square root.
3. The shape of the data can show an outlier, a curve or a split that a single number would hide, so you look before you trust any summary.
4. The number $a$ is the intercept, the height of the line where $x$ is zero; the number $b$ is the slope, how much $y$ rises for each step in $x$.
5. Three steps along the bottom and seven up the side.
:::

## Check yourself

::: answer chk:f4-14-read-direction
The plant height and mass climb together. The air temperature and the time the heating stays on fall against each other, since colder days need more heating. The day of the week and the length of a fish show no tilt, because the day is a label with no bearing on the fish.
:::

::: answer chk:f4-14-read-r
An $r$ of 0.05 is positive but near zero, so there is almost no straight-line link in either direction. An $r$ of $-0.8$ is a strong falling link: as one measurement rises, the other drops, with little scatter. An $r$ of 0.9 is a strong climbing link: the two rise together, close to a line.
:::

::: answer chk:f4-14-slope-units
A slope of $-0.9$ means that each extra kilogram of body mass goes with about 0.9 fewer beats for each minute of resting heart rate. The minus sign says the link falls: across this range, heavier mammals have slower resting hearts.
:::

::: answer chk:f4-14-lurking
The size of the town drives both. A bigger town has more buildings for storks to nest on and more people to have babies, so the two counts rise together across towns of different sizes. The link is real in the data but says nothing about storks bringing babies, because the force behind it is the town size, which is neither of the two counts.
:::

::: answer chk:f4-14-extrapolate
Age 40 is far outside the range of 5 to 10 that the line was fitted to, so the slope of 6 centimetres for each year no longer holds. The true height-against-age curve rises through childhood, climbs fast in the teens, then flattens to a near-level plateau in adulthood, so height stops rising long before age 40 instead of climbing at 6 centimetres a year.
:::

## Recall

::: answer chk:f4-14-recall
1. Direction, then form, then strength.
2. It measures how tightly the points follow a straight line. It runs from $-1$ to $1$, and its sign gives the direction: positive for a climbing cloud, negative for a falling one.
3. It makes the summed squared vertical gaps from the points as small as can be. Its slope is how much the second measurement changes for each step in the first, in the units of the data.
4. The first measurement may drive the second; the second may drive the first; or a lurking variable may drive both. Only the first is the cause you are tempted to read.
5. Outside the range the straight-line form is a guess, and a biological relationship that looks straight over a short range often bends over a longer one, so the prediction drifts from the truth.
6. The range tells the reader where the line is known to hold, so they do not read it past the edge. The link-or-cause word tells the reader whether an experiment stands behind the claim, so they know whether to act on it as a cause or treat it as a lead.
:::

## Problems

::: answer exr:f4-14-read-scatter
1. Climbs, and the link is strong: longer fish are heavier. 2. Falls, and the link is moderate to strong: colder days keep the heating on longer. 3. No clear tilt: the number on the tag is a label and has no bearing on the chirp rate.
:::

::: solution exr:f4-14-read-scatter
A scatter plot climbs when the two measurements rise together and falls when one rises as the other drops. Length and mass of one species rise together closely, so the cloud climbs and is tight. A colder day calls for more heating, so temperature and heating time move in opposite directions and the cloud falls. The number painted on a cricket is a tag chosen by the recorder, with no tie to how fast the cricket chirps, so the points show no tilt.
:::

::: answer exr:f4-14-sign-of-r
1. The plot with $r = -1$. 2. The plot with $r = 0.1$. 3. Tightest to loosest, ignoring the sign: $r = -1$, then $r = 0.95$, then $r = -0.6$, then $r = 0.1$.
:::

::: solution exr:f4-14-sign-of-r
At $r = -1$ every point sits exactly on a falling straight line. The value nearest zero, $r = 0.1$, is the shapeless cloud with almost no tilt. Strength is the size of $r$ with the sign dropped, so the order is $|-1| = 1$, then $0.95$, then $0.6$, then $0.1$, which gives $r = -1$, $r = 0.95$, $r = -0.6$, $r = 0.1$.
:::

::: answer exr:f4-14-slope-meaning
1. Each extra centimetre of leaf length goes with about 0.4 more grams of mass. 2. $\hat{y} = -1 + 0.4 \times 10 = 3$ grams. 3. The intercept is the mass the line gives at a length of zero, which is both outside the data and a negative mass, and no leaf has either.
:::

::: solution exr:f4-14-slope-meaning
The slope is the change in the second measurement for each unit of the first, so a slope of 0.4 means 0.4 more grams for each extra centimetre. At a length of 10 centimetres the line gives $\hat{y} = -1 + 0.4 \times 10 = 3$ grams. The intercept $-1$ is the height of the line at length zero; a leaf of zero length is not a real leaf, and a negative mass cannot be measured, so the intercept only pins the line and is not a mass.
:::

::: answer exr:f4-14-line-predict
1. $\hat{y} = 3 + 4 \times 2 = 11$ grams. 2. $\hat{y} = 3 + 4 \times 5 = 23$ grams. 3. $\hat{y} = 3 + 4 \times 10 = 43$ grams.
:::

::: solution exr:f4-14-line-predict
Put each day into the line $\hat{y} = 3 + 4 x$. On day 2, $3 + 8 = 11$; on day 5, $3 + 20 = 23$; on day 10, $3 + 40 = 43$. Each extra day adds 4 grams, the slope, so the predictions rise by 4 for each day.
:::

::: answer exr:f4-14-range
1. Inside the range: 15 and 22. Outside: 5 and 30. 2. Trust the predictions at 15 and 22, which lie inside or at the edge of the data; do not trust 5 or 30. 3. The line is a formula that gives a number for any temperature you put in, whether or not anyone measured there.
:::

::: solution exr:f4-14-range
The data run from 14 to 22 degrees, so 15 and 22 lie inside that range and 5 and 30 lie outside it. A prediction is safe only inside the range, so the readings at 15 and 22 can be trusted and the readings at 5 and 30 cannot. The line still returns a value at 5 or 30 because it is a rule that works on any number, but a value from outside the data is a guess, not a result.
:::

::: answer exr:f4-14-compute-r
1. Means $\bar{x} = 3$ and $\bar{y} = 9$; the $x$ deviations are $-2, -1, 0, 1, 2$ and the $y$ deviations are $-5, -2, -1, 3, 5$. 2. $\sum (x_i - \bar{x})^2 = 10$, $\sum (y_i - \bar{y})^2 = 64$, and $\sum (x_i - \bar{x})(y_i - \bar{y}) = 25$. 3. $r = 25 / \sqrt{10 \times 64} = 0.99$, a tight climbing link.
:::

::: solution exr:f4-14-compute-r
The water amounts $1, 2, 3, 4, 5$ have mean 3, so their deviations are $-2, -1, 0, 1, 2$, which square and add to 10. The heights $4, 7, 8, 12, 14$ add to 45 and so have mean 9, giving deviations $-5, -2, -1, 3, 5$, which square and add to 64. The paired products are $10, 2, 0, 3, 10$, which add to 25. So $r = 25 / \sqrt{10 \times 64} = 25 / \sqrt{640} = 0.99$. The value is near one, so the heights climb with the water almost without scatter.
:::

::: answer exr:f4-14-fit-line
1. $b = 25 / 10 = 2.5$ centimetres for each millilitre. 2. $a = 9 - 2.5 \times 3 = 1.5$ centimetres. 3. The line is $\hat{y} = 1.5 + 2.5 x$; the slope of 2.5 means each extra millilitre of water for each day goes with about 2.5 more centimetres of height.
:::

::: solution exr:f4-14-fit-line
The slope is the sum of the paired products over the sum of the squared deviations of the first measurement, $b = 25 / 10 = 2.5$. The intercept fixes the height so the line runs through the two means, $a = \bar{y} - b \bar{x} = 9 - 2.5 \times 3 = 1.5$. So the line is $\hat{y} = 1.5 + 2.5 x$, and its slope of 2.5 says the height rises by about 2.5 centimetres for each extra millilitre of water a day.
:::

::: answer exr:f4-14-residuals
1. The fitted values are $4, 6.5, 9, 11.5, 14$. 2. The gaps $y - \hat{y}$ are $0, 0.5, -1, 0.5, 0$. 3. They add to $0$, which is what the gaps of a least-squares line must do.
:::

::: solution exr:f4-14-residuals
Put each water amount into $\hat{y} = 1.5 + 2.5 x$ to get the fitted heights $4, 6.5, 9, 11.5, 14$. Subtract each from the measured height $4, 7, 8, 12, 14$ to get the gaps $0, 0.5, -1, 0.5, 0$. Their sum is $0$. The least-squares line is set so the gaps above it balance the gaps below, so they always add to zero, which is why their sum is no measure of fit and the squared gaps are used instead.
:::

::: answer exr:f4-14-estimate-slope
1. About $(2.0 - 0.5) / (35 - 20) = 1.5 / 15 = 0.1$ metres for each second for each degree. 2. Reading back to 0 degrees, about $0.5 - 0.1 \times 20 = -1.5$ metres for each second. 3. No: a negative running speed is impossible, and 0 degrees is far below the measured range.
:::

::: solution exr:f4-14-estimate-slope
The slope is the rise over the run between the two read points: the speed rises by $2.0 - 0.5 = 1.5$ metres for each second across $35 - 20 = 15$ degrees, so the slope is about $1.5 / 15 = 0.1$. To read the intercept, step the line back from 20 degrees to 0 degrees, a drop of $0.1 \times 20 = 2.0$, giving about $0.5 - 2.0 = -1.5$. That is a negative speed at a temperature well outside the data, so it only pins the line and is not a speed the lizard could run.
:::

::: answer exr:f4-14-lurking
1. The age of the person. 2. Older people have both more grey hair and a higher heart-attack risk, so age makes the two rise together without grey hair playing any part. 3. Compare people of the same age, or across narrow age bands, to see whether anything about grey hair adds to the risk once age is held fixed.
:::

::: solution exr:f4-14-lurking
Across people of all ages, age climbs with both grey hair and heart-attack risk, so age is a lurking variable that drives the link. The correlation is real but empty as evidence about grey hair, because the force behind it is the age that neither measurement is. To test grey hair itself, you must hold age fixed, by comparing people of the same age or splitting the sample into narrow age bands, and look for any link that remains inside a band.
:::

::: answer exr:f4-14-interpret-report
1. The survey can show that coffee drinking and length of life go together; it cannot show that coffee causes a longer life. 2. Wealth and general health are two lurking variables: better-off and healthier people may both drink more coffee and live longer. 3. In place of lengthens it should write goes together with, or is linked to.
:::

::: solution exr:f4-14-interpret-report
The survey changed nothing on purpose, so it can report only that the two measurements move together, not a cause. Any number of lurking variables could sit behind the link: wealth, general health, or how active a person is. A person who is ill, for one, may both drink less coffee and die sooner, and that would make the link with no help from the coffee. An honest report keeps to the word the data earn, so it says coffee drinking is linked to a longer life, not that coffee lengthens life, and it points to the experiment that a cause would need.
:::

::: answer exr:f4-14-curve
1. The link is a curve that rises to a peak and falls, so the climbing half and the falling half cancel and leave $r$ near zero. 2. A scatter plot of rate against temperature. 3. A correlation near zero rules out a straight-line link, not every link; a strong curved link can give $r$ near zero.
:::

::: solution exr:f4-14-curve
The correlation sees only the straight-line part of a link. The enzyme's rate climbs to a peak near 40 degrees and falls after, so over the whole range the rising half and the falling half pull $r$ in opposite directions and cancel, leaving it near zero even though rate and temperature are closely tied. The plot would have shown the bend at once, which is why it comes first. A small $r$ means no straight line, not no link, so it rules out a straight-line tie but leaves a curved one open.
:::

::: hint exr:f4-14-slope-correlation
Write $r = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}$ and each standard deviation as the root of its sum of squared deviations over $n - 1$. Put these into $r \, s_y / s_x$ and watch the $n - 1$ terms and one square root cancel.
:::

::: answer exr:f4-14-slope-correlation
1. With $s_x = \sqrt{\sum (x_i - \bar{x})^2 / (n-1)}$ and $s_y$ likewise, the ratio $s_y / s_x = \sqrt{\sum (y_i - \bar{y})^2 / \sum (x_i - \bar{x})^2}$, since the $n - 1$ cancels. Multiplying $r$ by this ratio cancels one of the two square roots in $r$ and leaves $r \, s_y / s_x = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$, which is the first form of $b$. 2. Both standard deviations are positive, so $b$ and $r$ share the sign of the sum of the paired products. 3. If $r = 0$ then $b = 0$: the line is flat and predicts the mean $\bar{y}$ for every $x$.
:::

::: hint exr:f4-14-through-means
Put $x = \bar{x}$ into $\hat{y} = a + b x$ and use $a = \bar{y} - b \bar{x}$ in place of $a$.
:::

::: answer exr:f4-14-through-means
1. $\hat{y} = (\bar{y} - b \bar{x}) + b \bar{x} = \bar{y}$. 2. The line always passes through the point of the two means, $(\bar{x}, \bar{y})$. 3. The mean of the first measurement always lies inside the range of the data, and most often near its middle, so a reading at $\bar{x}$ is far from the risky edges.
:::

::: hint exr:f4-14-critique
Name the two measurements and which way the reported link runs. Then search for a third thing that could move both, and set out the experiment with its control and its one changed thing that would be needed to earn the word cause.
:::

::: answer exr:f4-14-critique
A strong answer names the two measurements and the direction of the reported link, points out that the data were gathered with nothing changed on purpose, and names at least one lurking variable that could drive both. It then describes the experiment that a cause would need: units assigned to groups by chance, one thing changed on purpose, the rest held fixed, and a control group, so that only luck can line up a lurking variable with the treatment.
:::

::: hint exr:f4-14-own-data
Choose axes that run a little below your smallest value and a little above your largest, and plot every pair. Work out the two means, the deviations, the three sums, then the correlation and the slope and intercept. Mark the line on the plot and state the range you fitted.
:::

::: answer exr:f4-14-own-data
A good write-up shows a scatter plot of all the pairs on sensible axes, with the direction, form and strength read by eye. It gives the correlation coefficient and the least-squares line, with the line drawn across the points. It ends with a sentence on what the slope means in the units measured, the range of the first measurement that the line was fitted to, and at least one lurking variable that the gathered data cannot rule out.
:::
