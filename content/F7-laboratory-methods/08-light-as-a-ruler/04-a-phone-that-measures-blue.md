---
title: A phone that measures blue
---

You need no grey box to test this law. A phone has millions of small detectors behind its lens, and about a quarter of them stand behind red filters. White paper is the lamp. Volume F6, in its chapter Pictures of data, shows how a program reads the red value of a patch of a photograph.

A picture file does not store the amount of light. The phone bends the numbers, so that dark parts look right on a screen. For a first test this does little harm. Where the bend is close to a power of the light, it multiplies every absorbance by one and the same factor. The line gets less steep and stays a line. So compare the cups of one photograph with each other, and never with an instrument.

::: lab lab:f7-08-phone-colorimeter (A phone as an instrument for blue) {kind=home kit=phone adult=true hazard=1 minutes=120 days=1 replicates=5 people=none control="a second cup of plain water in each photograph, the blank" number=29}
*Question.* Is the phone's absorbance of blue water proportional to the dye and to the depth, how little dye can it see, and how much dye is in a cup that somebody else has mixed?

*Your prediction.* The cup with 2 spoons of blue stock gives some value. What will twice the depth of the same water give? Write it down as a multiple.

::: safety
Food dye stains clothes, skin and wood, so work on a tray and wear old clothes. Use plastic cups, and mop up spilled water at once, for wet floors are slippery. Nobody drinks from the cups during the work. An adult is there when children take part.
:::

*You need.* The phone kit of this series, blue food dye, water, a teaspoon, white paper, and eight clear plastic cups of one kind with straight walls.

*Steps.*

1. Mix a stock of blue dye in a glass. You must still be able to read large print through it.
2. Prepare six cups with 0, 0, 1, 2, 3 and 4 spoons of stock, and fill each up with water to 10 spoons. The first cup is the reference, and the second is the blank.
3. A helper mixes cup 7 with 1 to 4 spoons, also with parts of a spoon, and notes the amount in secret.
4. Cup 8 gets 4 spoons of stock and 16 of water. It holds the same blue as the cup with 2 spoons, at twice the depth. Check the depth with a ruler.
5. Set the cups on white paper by a window, out of direct sun. Take one photograph of all eight from straight above, without flash.
6. Read the red value of a patch in the middle of each cup. The phone's absorbance is the logarithm of the red value of cup 1 divided by the red value of the cup.
7. Empty the cups and mix all again, five times. The helper keeps the same secret number. Change the places of the cups each time.

| Round | 0 | 1 | 2 | 3 | 4 | unknown | 2, twice the depth |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | -0.010 | 0.115 | 0.237 | 0.367 | 0.473 | 0.319 | 0.485 |
| 2 | 0.002 | 0.118 | 0.255 | 0.378 | 0.503 | 0.320 | 0.474 |
| 3 | 0.010 | 0.126 | 0.255 | 0.382 | 0.487 | 0.323 | 0.491 |
| 4 | 0.009 | 0.126 | 0.260 | 0.363 | 0.490 | 0.305 | 0.504 |
| 5 | 0.007 | 0.128 | 0.235 | 0.373 | 0.491 | 0.335 | 0.488 |

The table holds simulated data: no one has done this lab yet with our kit. Replace them with your own. A blank can be negative, because it and the reference are two cups of water.

*From counts to an answer.* Draw all 25 points of the first five columns and put the line of least squares through them, as in Volume F4, Lines. That is your [[calibration-line|calibration line]]. @fig:f7-08-calibration-line shows it, and the next example works out the rest.

*What could be wrong.* A shadow or the picture of the window in the water darkens one place, so the places change in each round. If the last point lies below the line, the phone's numbers bend there: dilute the stock.

*What next.* Try a yellow dye. Which of the three values of the picture must you read now?
:::

::: figure fig:f7-08-calibration-line {fig=f7-08-calibration-line width=1 alt="A chart of the absorbance for red light against the spoons of blue stock in the cup, from 0 to 4. Five points stand close together over each whole number, near a straight line from 0 to about 0.5. A dashed line leads from the absorbance 0.32 of the unknown cup to the line and down to 2.6 spoons."}
The line of the lab with the simulated data. The five points over each number are drawn side by side so that you can see them all. The bar on the lower axis is the interval of the unknown cup.
:::

::: example ex:f7-08-unknown-cup (Reading the unknown, with the simulated data)
*The line.* Least squares gives a slope of $b = 0.122$ for each spoon and an intercept of $a = 0.003$. The points scatter about the line with a standard deviation of $s = 0.0088$.

*The unknown.* Its five values have the mean 0.320, so
$$ x = \frac{0.320 - 0.003}{0.122} = 2.60 $$
spoons.

*The interval.* A scatter of 0.0088 in the absorbance is a scatter of $0.0088/0.122 = 0.072$ in spoons. The mean of 5 readings of the unknown is uncertain, and so is the line, which rests on 25 points and is surest near 2 spoons. Together they give
$$ 2.07 \times 0.072 \times \sqrt{\frac{1}{5} + \frac{1}{25} + \frac{(2.60 - 2)^2}{50}} = 0.07. $$
The factor 2.07 makes it an interval of 95 percent for 25 points, and 50 is the sum of the squared distances of the 25 dye values from their middle. So the cup holds from 2.53 to 2.67 spoons.

*The smallest amount.* The five blanks have the standard deviation 0.0082. A signal is safely different from water when it lies about three times this value above the blank. That is $3 \times 0.0082/0.122 = 0.20$ spoons, the [[limit-of-detection|limit of detection]].

*Twice the depth.* Cup 8 has the mean 0.488, and the cup with 2 spoons has 0.248. The ratio is 1.97. The proposition says 2, and the difference is as large as the scatter allows.
:::

The interval holds the scatter of mixing and reading. It does not hold an error that all cups share, such as a stock that was too weak. For that you need another control: a cup with a known amount, mixed by another person.

::: check chk:f7-08-outside-the-line
A new cup has the phone's absorbance 0.80. The line gives $(0.80 - 0.003)/0.122 = 6.5$ spoons. Why should you not write this number down, and what do you do in place of it?
:::
