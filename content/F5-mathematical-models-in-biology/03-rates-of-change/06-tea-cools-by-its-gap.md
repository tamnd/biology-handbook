---
title: Tea cools by its gap
---

The quail is still away from her nest. An egg does not hold things that leave one by one, as the blood holds caffeine. It holds warmth. But put your hand round a cup of tea and wait. The tea cools fast at first, then more slowly, and at last it has the warmth of the room and stays there. Is it the same equation?

## The gap is what drains away

Tea at the warmth of the room does not cool at all. Tea a little above the room cools a little. What drives the loss is the distance of its temperature from that of the room. In 1701 Isaac Newton printed, in Latin and without a name, a short paper on degrees of heat, in which a hot body loses heat in proportion to this difference [@newton1701; @winterton1999]. Written as a rate equation, with $T$ for the temperature of the tea and $T_\mathrm{room}$ for the room:

$$ \frac{dT}{dt} = -g\,(T - T_\mathrm{room}). $$ {#eq:f5-03-cooling}

Call the gap $u = T - T_\mathrm{room}$. The room stays as it is, so $u$ changes at the same rate as $T$, and $du/dt = -g\,u$. This is @eq:f5-03-decay with another letter. In words: *the tea loses equal shares of the gap that is still open.* We need no new mathematics: $u = u_0\,e^{-g t}$.

That answers the second question of your prediction. In a room at 25 °C, tea at 65 °C has a gap of 40 degrees, and tea at 45 °C a gap of 20. The hotter cup loses about twice as many degrees in the next minute.

::: example ex:f5-03-tea-at-ten (A cup after ten minutes)
A cup of tea has 50 °C in a room at 26 °C, so the gap at the start is 24 degrees. Say that $g$ is 0.030 per minute, a made-up value. After ten minutes the share $e^{-0.030 \times 10} = 0.74$ of the gap is left. That is $0.74 \times 24 = 17.8$ degrees, so the tea has $26 + 17.8 = 43.8$ °C.
:::

The law is a rule of thumb. The air above a hot cup streams faster when the gap is large, and hot tea also loses heat as steam. Both make $g$ larger at the start.

## Eggs without their mother

How fast do eggs cool on a cold evening, and does it help them to lie together? Miroslav Šálek and Markéta Zárybnická measured it with eggs of the Japanese quail (*Coturnix japonica*) and a camera that sees warmth.

::: evidence ev:f5-03-quail-eggs (Does the gap of an egg close by equal shares?)
*Question.* Does the shell of a warm egg cool by a constant share of its gap to the air, and does the share depend on where the egg lies?

*Method.* Fresh eggs lay at 38 °C in an incubator for an hour and then stood in air at 12 °C. The camera read the temperature of the shell at nine points of each egg. There were 17 lone eggs, with three pictures of each. Groups of eight eggs lay in a hollow, with a picture about every 79 seconds for half an hour [@salek2015]. We took the means from the open table of the authors.

*Control.* All eggs had the same heating, the same air and the same camera. The inner and the outer part of a group were read on the same picture, so they differ only in their place.

*Result.* On a logarithmic axis the gap of a group falls near a straight line. In the group of @fig:f5-03-quail-eggs the outer part loses 4.0 percent of its gap per minute and the inner part 2.7 percent. For the lone eggs one line through the three means gives 8.9 percent per minute.

*Rules out.* Cooling at a constant speed is ruled out: a lone egg lost 11.2 degrees in the first 8.8 minutes and only 3.2 in the next 7.9.

*Open.* The law is not exact for the shell. For the lone eggs the share is about 10 percent per minute at first and 7 percent later. The groups lay in a hollow and the lone eggs did not, so the comparison between them mixes the neighbours with the hollow.
:::

::: figure fig:f5-03-quail-eggs {fig=f5-03-quail-eggs width=1 alt="Two graphs of measured temperatures of eggshells in air at 12 degrees Celsius. Panel a: shell temperature against minutes. In 34 minutes the dots for the inner part of a group of eight eggs fall from 32 to 20 degrees, and those for the outer part from 33 to 18. Three dots for lone eggs fall from 31 to 16 in 17 minutes. Dashed lines of the model run through each set. A dotted line marks the air. Panel b: the gap to the air on a logarithmic axis. The three sets lie near straight lines, the lone eggs on the steepest."}
Warm quail eggs in air at 12 °C. (a) The temperature of the shell. (b) The gap to the air on a logarithmic axis. Dots are means over the points of a picture, and lines are the law of equal shares with one $g$ for each set. The group is clutch 1 in the arranged order, with 28 pictures. Data of @salek2015, CC BY, means by the authors of this book.
:::

::: example ex:f5-03-egg-gap (Compute the rate of a lone egg)
*Take the gaps.* The mean shell of the 17 lone eggs had 30.68 °C at the start, 19.47 °C after 8.84 minutes and 16.23 °C after 16.71 minutes. The air had 12 °C. So the gaps are 18.68, 7.47 and 4.23 degrees.

*Take the share per minute over the first interval and over the second:*
$$ \frac{\ln (18.68 / 7.47)}{8.84} = 0.104, \qquad \frac{\ln (7.47 / 4.23)}{16.71 - 8.84} = 0.072. $$

*Judge.* If the law were exact, both would be the same. The share went down by nearly a third, so one $g$ describes these eggs only roughly. A line through all three points gives 0.089 per minute, and with it the gap halves in about 7.8 minutes. In the middle of the group it halves in 26 minutes.
:::

So the middle of the group keeps its warmth about three times as long as a lone egg. Less of its surface faces the cold air, and the hollow may help too. In the model all this is one number, $g$.

## Watch it at home

::: lab lab:f5-03-tea-cools (Tea cools with and without a lid) {kind=home kit=kitchen hazard=1 minutes=240 days=1 replicates=5 control="a second cup of the same kind with the same warm water and a loose lid, on the same table at the same time" people=none}
*Question.* Does a cup of warm water lose the same share of its gap in each interval, and what does a loose lid do to the share?

*Your prediction.* Write it down before you start. After how many minutes will the gap of each cup be half of what it was?

::: safety
Use water that is warm and never boiling, at most 50 °C, as from a warm tap. The lid must lie loosely, so that warm air can escape. Keep the cups in the middle of the table, away from small children and from cables. If a glass thermometer breaks, do not touch the pieces. Do not drink the water of the experiment.
:::

*You need.* Two equal cups, a loose lid or a saucer, a kitchen thermometer that shows at least half degrees, a clock, warm water from one jug, paper and a pocket calculator.

*Steps.*

1. Measure the temperature of the room beside the cups, in the shade, and write it down.
2. Fill both cups from the same jug to the same height. Cover one with the loose lid.
3. Stir each cup once, read its temperature and start the clock.
4. Repeat the reading each two minutes for 40 minutes. Lift the lid only to read, always for the same short time.
5. Measure the room again at the end.
6. Do the whole run five times, and change the cup that gets the lid each time. Five runs fill a morning and an afternoon.

*Your table.* Write the time, the two temperatures, the two gaps to the room, and the logarithm of each gap. The table here shows each fifth reading and has simulated data, made by us with the equation and a random error of reading. No one has done this lab yet with our kit.

| Minutes | Open cup, °C | Lid, °C | Gap, open | Gap, lid | Gap, open, over the one before |
|---|---|---|---|---|---|
| 0 | 48.0 | 48.0 | 22.0 | 22.0 | |
| 10 | 41.5 | 43.5 | 15.5 | 17.5 | 0.70 |
| 20 | 37.0 | 40.5 | 11.0 | 14.5 | 0.71 |
| 30 | 33.5 | 37.5 | 7.5 | 11.5 | 0.68 |
| 40 | 31.5 | 35.5 | 5.5 | 9.5 | 0.73 |

*Work with the numbers.* The room was at 26 °C. In each ten minutes about 70 percent of the gap is left, the sign of equal shares. Then plot the logarithm of the gap against the time, lay a ruler through the dots and read the slope. For the table, the open cup has $g = \ln(22.0/5.5)/40 = 0.035$ per minute and the covered cup $\ln(22.0/9.5)/40 = 0.021$. Give the mean of your five runs and the smallest and largest value.

*What could be wrong.* The room may warm up. The thermometer needs some seconds to follow. Steam may put the first points of the open cup on a steeper line, and this is a finding and not a mistake.

*Cleaning.* Pour the cool water into the sink or on a plant, and wash the cups.
:::

::: check chk:f5-03-gap-not-temperature
A bottle of water from the fridge at 5 °C stands in a room at 25 °C. What does @eq:f5-03-cooling say about its temperature? Which sign has the gap, and what happens to it?
:::
