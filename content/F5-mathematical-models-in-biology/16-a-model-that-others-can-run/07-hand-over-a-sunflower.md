---
title: Hand over a sunflower
---

A sunflower in June grows five centimetres in a day, and in August it stops. *Why does it stop?* The curve of Reed and Holland does not say. It says when, and how high. This is the last project of the volume, and you do all of it yourself: ask, draw, solve, fit, doubt and hand over. The sheet that you kept from Chapter 1, What a model is for, will do as well. Then go through the same steps with your own boxes.

:::: lab lab:f5-16-hand-over-a-sunflower (Build, check, fit and hand over) {kind=data data=sunflower-1919 minutes=180}
*Question.* Can you build a small model of a growing sunflower that a stranger runs, from your sheet only, to the same three digits?

*Your prediction.* Which line of your sheet will the stranger ask about first? Write it down and seal it in an envelope.

*You need.* The twelve heights of @tbl:f5-16-rebuild, squared paper, a pocket calculator with $\ln$ and $\mathrm{e}^x$, and one friend.

*Work.*

1. *Ask.* Write the question on top of the sheet: how does the mean height of sunflowers in one field change in one summer?
2. *Draw.* One box, $h$. One solid arrow into it, *growth*. A dashed arrow with a plus sign from the box to the growth, for a larger plant has more leaves. A dashed arrow with a minus sign, for a plant near its final height grows less.
3. *Write the rule.* It is @eq:f5-16-growth-rule. Check the units, and check the two ends: what does the rule say for a small $h$, and what for $h = H$?
4. *Choose $H$.* It must lie above each height that you want to use. Take \qty{261}{cm} at first. Later you try others.
5. *Find $r$ from two rows.* Work out $\ln \bigl( h/(H-h) \bigr)$ for day 14 and day 56. On the logistic curve this quantity rises in a straight line, by $r$ in each day.
6. *Find the middle.* The line passes through zero on day $t_{1/2}$.
7. *Run it.* Work out the twelve heights with the closed formula, and lay the curve through the dots on squared paper.
8. *Doubt it.* Write down measured minus calculated for each day. Look at the signs before you look at the sizes.
9. *Try another $H$.* Repeat steps 5 to 8 with 258 and with 264. Which of the three has the smallest sum of squared differences?
10. *Hand it over.* Fill in the sheet of @tbl:f5-16-sheet. Give the sheet to your friend and be silent. Write down each question that you hear.

*What could be wrong.* The heights are means of 58 plants. A mean of many S-curves that start at different times is flatter than the curve of one plant. And two rows decide your $r$, so an accident on one of these days goes into the model.

*Next.* Ask the friend for the height on day 28. If it is not yours, look together for the first line where you differ.
::::

## What we found

Do the work before you read this.

::: example ex:f5-16-fit-by-hand (Two rows give the curve)
Take $H = \qty{261}{cm}$. On day 14 the height is 36.36, so $\ln(36.36/224.64) = -1.821$. On day 56 it is 228.30, so $\ln(228.30/32.70) = 1.943$. The line rises by $1.943 + 1.821 = 3.764$ in 42 days, and so
$$ r = \frac{3.764}{\qty{42}{d}} = \qty{0.0896}{d^{-1}}. $$
We round it to 0.090 per day. From $-1.821$ on day 14 to zero it takes $1.821/0.0896 = 20.3$ days, so $t_{1/2}$ is day 34.3.
:::

Run the curve with $H = 261$, $r = 0.090$ and $t_{1/2} = 34.3$. From day 7 to day 42 it gives 20.6, 36.2, 60.6, 94.5, 134.6 and 174.0 centimetres. From day 49 to day 84 it gives 206.1, 228.6, 242.7, 250.9, 255.5 and 258.1. The differences, measured minus calculated, are $-2.7$, 0.2, 7.2, 3.6, $-3.6$, $-4.5$, $-0.6$, $-0.3$, 4.4, $-0.4$, $-1.7$ and $-3.6$.

Their squares add up to 141. For the curve of 1919 the sum is 340. So your afternoon has beaten the printed curve, by this measure. A computer that searches all three constants comes to 127, with $H = 261.0$, $r = 0.0877$ and $t_{1/2} = 34.3$. The method of Chapter 14, Fitting, does this.

And the doubt? The signs come in groups: above the curve on days 21 and 28, below it from day 35 to day 56. The logistic curve is a good short description of these plants, and it is not the whole truth about them. Willy Feller showed in 1940 that other S-shaped curves with three constants fit such data as well [@feller1940].

## One curve, two stories

Now ask again why the growth stops. In your drawing the *size* stops it: a dashed arrow with a minus sign leads from the box to the growth. But Reed and Holland reported something else about their plants. The growth began to slow down at the time when the flower bud took shape, and after the head was pollinated it stopped [@reed1919]. So here is a rival. In it the plant follows a *clock*, and its size does not matter for the stop:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{r \, h}{1 + \mathrm{e}^{\,r (t - t_{1/2})}}. $$ {#eq:f5-16-clock}
Early in the summer the power of e is small, and the plant grows by $r\,h$. Late in the summer the growth dies out, whatever the height.

Which of the two fits better? Neither. They give *the same curve*, to the last digit. On the curve of @eq:f5-16-growth-rule the height is $h = H/(1 + \mathrm{e}^{-r(t - t_{1/2})})$. Work out the brake for this height. Then multiply top and bottom by $\mathrm{e}^{\,r(t - t_{1/2})}$:
$$ 1 - \frac{h}{H} = \frac{\mathrm{e}^{-r(t - t_{1/2})}}{1 + \mathrm{e}^{-r(t - t_{1/2})}} = \frac{1}{1 + \mathrm{e}^{\,r(t - t_{1/2})}}. $$ {#eq:f5-16-same-brake}
The brake that depends on size and the brake that depends on time are equal at each moment of this summer. No number in the table can decide between the two stories.

So disturb the plants. Suppose that a cold week after day 35 stops all growth. @fig:f5-16-one-curve-two-stories shows what each story forecasts.

::: figure fig:f5-16-one-curve-two-stories {fig=f5-16-one-curve-two-stories width=1 alt="Left, two diagrams. a, size brakes: a box h with a solid arrow growth into it, a dashed arrow with a plus sign and a dashed arrow with a minus sign from the box to the growth. b, a clock brakes: the same box and plus arrow, and the minus arrow comes from a small clock. Right, panel c: height in centimetres against days from 0 to 100. Both lines run together to 135 on day 35 and stay flat until day 42. Then the solid line named size rises to about 260, and the dashed line named clock rises to about 201."}
Two stories that no undisturbed summer can tell apart. (c) A pause in the growth from day 35 to day 42 separates them. Calculated with the constants of this section, and not measured.
:::

If size is the brake, the plants stop at 134.6 centimetres for a week, go on where they were, and reach 261 all the same. If the clock is the brake, it runs on during the cold week. The plants lose the growth of that week and never get it back.

::: example ex:f5-16-lost-week (How much is lost?)
In the story of the clock the height is multiplied by the same factor in each period, pause or no pause. In the lost week it would have gone from 134.6 to 174.0, so a factor of $134.6/174.0 = 0.774$ is missing for ever. The plants end at $0.774 \times 261 = 202$ centimetres. The two stories differ by 59 centimetres, and you can see that with a stick.
:::

We know of no such measurement on these plants, and we did not search the whole literature. There is also a trap: the cold may stop the clock as well as the stem. Then the plants would reach 261 with a clock inside, and you would thank the wrong story. A good experiment looks at the flower bud in the cold week too.

## The sheet

Here is the hand-over sheet for the sunflower, version `2.0`. It has seven lines.

| Line | What stands there |
| --- | --- |
| Question and drawing | How does the mean height of 58 sunflowers in one field change in one summer? One box $h$, growth into it, size drives it and brakes it. Not for: one single plant, or the reason why growth stops |
| Rule | $\mathrm{d}h/\mathrm{d}t = r\,h\,(1 - h/H)$ |
| State variable | $h$, mean height above the ink mark, in cm. On day 0: 11.4 cm, from the curve; the plants had 10 cm |
| Parameters | $r = 0.090$ per day and $H = 261$ cm, both fitted by hand to Table 1 of Reed and Holland (1919), rows of day 14 and day 56 |
| Method | closed formula; also Runge-Kutta with steps of 1 day, and half the step gives the same four digits |
| Check values | start rate 0.981 cm per day; 20.6 cm on day 7; 94.5 cm on day 28; 228.6 cm on day 56 |
| Rights and place | CC0; version `2.0`, with version `1.0` beside it; data: `sunflower-1919`; the address of the archive |

: One sheet that lets a stranger run the model. {#tbl:f5-16-sheet}

Version `1.0` was the curve of 1919 with $H = 254.5$. The new one gives other heights, so the first part of the number goes up. And look at the first line again: it says what the model is *not* for.

::: check chk:f5-16-does-it-pass
Your friend runs the sheet and reports 0.981 centimetres per day at the start and 90.0 centimetres on day 28. Which line of the sheet do you talk about, and what did your friend probably do?
:::

::: check chk:f5-16-second-pause
Suppose that the pause comes in the week after day 70 and not after day 35. Why is this a bad week to tell the two stories apart?
:::

Your model is on its way. Models of other sizes go the same way, and not all of them fit on one sheet.
