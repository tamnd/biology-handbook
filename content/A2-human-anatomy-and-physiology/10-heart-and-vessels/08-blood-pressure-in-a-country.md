---
title: Blood pressure in a country
---

A nurse puts the cuff round your arm and reads two numbers. Are they high or low? You can only say so when you know the numbers of other people. How do you measure a country of more than 300 million? You ask a few thousand of them, and you choose them with care.

## Seven thousand arms for 287 million

The survey NHANES sends teams through the United States. They invite people picked by a plan, talk with them and measure them. From August 2021 to August 2023 they took the blood pressure with an automatic cuff, three times after five minutes of sitting still [@nhanes2023bpxo]. The files are free for everybody and hold no names. Our data set `nhanes-pressure` has 7,518 people from 8 years upwards, with sex, age, height and the mean of their readings. The survey has two groups for sex, women and men, and so has our table.

One column needs a word. The plan does not pick everybody with the same chance. It invites some groups more often on purpose, old people for example, because otherwise too few of them would be there to say anything. So one row does not stand for one person. The *survey weight* says for how many people of the country it stands [@nhanesweights]. In our file one row stands for as few as 4,600 people or for as many as 227,000.

::: example ex:a2-10-weights (Two people and their weights)
Suppose a survey has two people only. One is 25 years old, has 112 mmHg and stands for 200 thousand people. The other is 75, has 130 mmHg and stands for 50 thousand. The plain mean is $(112 + 130)/2 = 121$. The country has four times as many people like the first, so the weighted mean is $(200 \times 112 + 50 \times 130)/250 = 115.6$. The plain mean answers the question "what is the mean of the people who came?". The weighted one answers "what is the mean of the country?".
:::

## Your turn

You can do this lab with pen and paper and the small table, or with the whole file and a program.

::: lab lab:a2-10-pressure-in-a-country (Blood pressure and age in a country) {kind=data data=nhanes-pressure minutes=60}
*Question.* How do the systolic and the diastolic pressure of adults change with age, and how much do the survey weights change the mean of the country?

*Your prediction.* Sketch two lines over the age from 18 to 80, one for each number. Do both go up? Then guess: is the weighted mean of all adults higher or lower than the plain one?

*Work.*

1. The table gives the means of each age group, with weights, for women and men together.

| Age | People measured | Stand for (million) | Systolic (mmHg) | Diastolic (mmHg) |
| --- | --- | --- | --- | --- |
| 18 to 29 | 882 | 48.4 | 112.1 | 69.9 |
| 30 to 39 | 868 | 42.7 | 114.5 | 74.8 |
| 40 to 49 | 769 | 38.0 | 118.9 | 77.5 |
| 50 to 59 | 913 | 41.9 | 123.9 | 78.1 |
| 60 to 69 | 1,448 | 39.1 | 127.2 | 75.8 |
| 70 to 79 | 923 | 24.5 | 130.3 | 71.7 |
| 80 and over | 320 | 10.7 | 135.2 | 69.8 |

2. Draw both columns against the age, on one sheet.
3. Subtract the diastolic from the systolic number in each row. This difference is the *pulse pressure*. Draw it as a third line.
4. Get the mean systolic pressure of all adults in two ways: once with the people measured as the weights, and once with the millions.
5. With a program: read `extract/people.csv` and do step 4 with every row and its own weight. Then repeat the drawing for women and for men.

*Analysis.* Say in one sentence each: which number rises all the way, which one turns, and at what age. Compare the two means of step 4, and explain the sign of the difference from the first two columns.

*What you should see.* The systolic pressure rises from group to group, from 112 to 135. The diastolic one rises until about 50 to 60 years and then falls. So the pulse pressure widens from 42 to 65 mmHg. With the people as weights the mean is 122.6 mmHg, and with the millions 120.8. The survey invited many people over 60, and the plain mean is too high for the country.

*What could be wrong.* These are different people of one year, not the same people as they grow older. Some take medicine for their pressure, and they are in the table with the lower number. A visit to a measuring team can raise the pressure. And three readings on one day are not the pressure of a life.

*Next.* Look at the children from 8 to 17 in the file. Taller children have a higher systolic pressure, about 2.6 mmHg for each 10 cm. Is it the height, or is it the age? Compare only children of the same age.
:::

## What the lines mean

@fig:a2-10-nhanes draws the two numbers for women and men. Young men have a higher systolic pressure than young women, by about 11 mmHg between 18 and 29. After 70 the order has turned.

::: figure fig:a2-10-nhanes {fig=a2-10-nhanes width=1 alt="Panel a: mean systolic pressure of women and men by age, with weights. Women start at 101 millimetres of mercury at 8 to 12 years, have 107 at 18 to 29, and rise to 140 at 80 and over. Men start at 103, have 117 at 18 to 29, and level off at about 129 from 60 years on. The two lines cross at about 70 years. Panel b: mean diastolic pressure. Both lines rise from about 60 to 77 for women and 79 for men at 40 to 59 years, and fall to about 70 at 80 and over."}
Mean blood pressure by age and sex in the United States, 2021 to 2023, with survey weights: 7,518 people [@nhanes2023bpxo]. (a) Systolic. (b) Diastolic. The point for 80 and over is drawn at 83. Each point is a mean, and single people lie far from it on both sides.
:::

Why does the lower number fall in old age, while the upper one climbs? Think of the elastic aorta. When its wall gets stiffer with the years, it gives way less when the stroke comes, so the top gets higher. And it springs back less between two strokes, so the bottom gets lower. A study in the town of Framingham followed 2,036 people over many years, none of them on medicine. It saw the same turn in the same persons, after 50 to 60 years of age [@franklin1997].

And how far do single people lie from the mean? Of the men of 18 to 29, one in ten had less than 105 and one in ten more than 131 mmHg systolic. A mean is no rule for one body. What your own number means for you is a question for a doctor or nurse, who can measure it more than once.

::: check chk:a2-10-weights-without
A friend takes the plain mean of the ages in the file and says: "The mean adult in this country is 52 years old". With the weights it is 48. What has the friend overlooked?
:::
