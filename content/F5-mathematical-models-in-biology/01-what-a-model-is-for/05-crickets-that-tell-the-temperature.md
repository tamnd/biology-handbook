---
title: Crickets that tell the temperature
---

A warm evening, a tree in a garden, and somewhere in its leaves a tree cricket. You will not find it, but you can count its chirps. On a cool evening it chirps a little faster than a clock ticks. On a hot one it chirps so fast that you lose count.

In 1897 the physicist Amos Dolbear turned this into a rule. He gave the number of chirps per minute at a few temperatures, and one can be used to find the other [@dolbear1897]. With $C$ for the chirps per minute and $T$ for the air temperature in degrees Celsius, his numbers say

$$ C = 40 + 7.2 \,(T - 10). $$

Forty chirps per minute at 10 degrees, and 7.2 more for each degree above it. Dolbear used degrees Fahrenheit, and there the step is 4 chirps for each degree.

This is a mathematical model with no box at all. Nothing flows. Two quantities are tied together by a line, and the line has two parameters, 40 and 7.2.

## Describe

First of all the rule *describes*. It packs many counts into two numbers that you can write on a card. A description says how things were. It promises nothing about tomorrow, or about another garden.

## Predict

Now ask for more. Tonight you count 100 chirps in a minute. How warm is it? Turn the rule round:

$$ T = 10 + \frac{100 - 40}{7.2} = 18.3. $$

"It is 18 degrees" is a *prediction*: a statement about something that you have not looked at. Then you fetch a thermometer. A prediction can fail, and so it is worth more than a description.

Carl and Edward Bessey counted tree crickets in Lincoln, Nebraska, in the summer of 1897, and in autumn they read Dolbear's note [@bessey1898].

::: evidence ev:f5-01-crickets (Does the rule hold in another garden?)
*Question.* Does the chirping follow the temperature, and does Dolbear's rule hold in another place?

*Method.* The Besseys followed eight single crickets, each in its own tree, for a few days up to three weeks. They counted chirps and read a thermometer, 86 times in all [@bessey1898].

*Control.* On a cool evening they brought one cricket into a warm room. The hour and the season stayed the same.

*Result.* In a few minutes this cricket chirped nearly twice as fast as those outside, close to the rate of other evenings that were as warm as the room. Outdoors the counts lay near a straight line. It was not Dolbear's line: at 19.2 degrees four crickets gave 122, 121, 122 and 118 chirps, and his rule says 106.

*Rules out.* The time of day or the date does not set the rate, for the cricket in the room did not keep to the pace of those outside.

*Open.* Dolbear did not name the kind of cricket. Whether the crickets, the places or the way of counting made the difference, the papers do not say.
:::

@fig:f5-01-crickets shows how the prediction fails. All the dots lie above Dolbear's line. Yet they do lie near *a* line. The Besseys gave it too, and in our units it is about

$$ C = 45 + 8.5 \,(T - 10). $$

::: figure fig:f5-01-crickets {fig=f5-01-crickets width=1 alt="Chirps per minute from 0 to 220 against the air temperature from 10 to 30 degrees Celsius. 52 dots rise from 81 chirps at 12.5 degrees to about 195 at 28 degrees, with one dot at 207. A solid line named Dolbear, 1897 runs below all the dots. A dashed line named Bessey, 1898 runs through the middle of the dots, but below 16 degrees most dots lie above it."}
Tree crickets in Lincoln, Nebraska, in 1897. Each dot is one or more counts, read from the graph that the Besseys printed [@bessey1898], so it can be wrong by one or two chirps. The solid line is Dolbear's rule [@dolbear1897], and the dashed line is the rule of the Besseys.
:::

The *form* of the model travelled from one garden to the other, and the *parameters* did not. This is common in biology: the kind of rule holds widely, and its numbers must be measured again for each place and each species.

Below about 16 degrees most dots lie above even their own line. The Besseys saw this and wrote that a curve would do better. And far outside the dots, the rule talks nonsense.

::: example ex:f5-01-frozen-cricket (Ask the rule where nobody has counted)
Put a cold night of 4 degrees into Dolbear's rule:
$$ C = 40 + 7.2 \times (4 - 10) = -3.2. $$
A cricket cannot chirp minus three times. The rule reaches zero at about 4.4 degrees, since $10 - 40/7.2 = 4.4$. It is not to blame, for nobody asked crickets at that temperature. The mistake is to use it outside the range of its data.
:::

## What it does not do

Ask the line why a cricket chirps faster when it is warm. The line is silent. It has no muscle in it, no nerve and no wing.

So a model can predict well and explain nothing. A tide table is of this kind, with long columns of times that come true and no word about the Moon. Is the opposite possible as well, a model that explains, although nobody would bet on its numbers?

::: check chk:f5-01-a-count-at-night
You count 90 chirps in a minute. Work out the temperature with Dolbear's rule and with the rule of the Besseys. By how much do they differ? What would you do before you trust one of them in your own garden?
:::
