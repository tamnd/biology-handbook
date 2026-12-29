---
title: The way up is not the way down
---

Push a light switch slowly with one finger. For a while nothing happens, and then it snaps over. Push it back slowly. It does not snap at the same point. It holds past it and goes over nearer to the other end.

The bacteria do the same with a chemical signal. To see it in numbers, take a weaker loop: the ceiling is now $k = 95$ copies per hour, with $g = 0.5$ per hour and $K_\mathrm{half} = 100$ copies as before. Then $q = 95/50 = 1.9$, below 2. So with no signal this cell has only the empty state.

## Turn the question round

To find the states of rest for a given signal $s$ you would have to solve an equation of the third degree. Ask the other way round: *for which signal does the cell rest at $x$ copies?* At rest the signal must fill the gap between loss and making:
$$ s = g\,x - \frac{k\,x^2}{K_\mathrm{half}^2 + x^2}. $$ {#eq:f5-07-gap}

Two rows are left for you and your pocket calculator.

| Copies $x$ | Lost in an hour | Made by the loop | Signal needed |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 20 | 10 | 3.7 | 6.3 |
| 30 | 15 | 7.8 | 7.2 |
| 40 | 20 | 13.1 | 6.9 |
| 60 | 30 | 25.1 | |
| 80 | 40 | 37.1 | 2.9 |
| 95 | 47.5 | 45.1 | 2.4 |
| 120 | 60 | 56.1 | |
| 140 | 70 | 62.9 | 7.1 |
| 160 | 80 | 68.3 | 11.7 |

Read the last column. The signal that is needed goes up to about 7.2, then *down* to about 2.4, and then up again. For signals between 2.4 and 7.2 copies per hour the cell has three states of rest, two stable and one between them that is not. Outside this range there is one.

## One walk in six steps

::: mechanism mech:f5-07-walk (A switch that is pushed up and comes back by another way)
@fig:f5-07-walk-strip shows the same six moments. Each time the cell has time to come to rest.

1. *The signal is 2.* The cell rests at 4 copies. It is off.
2. *The signal is 6.* The cell is at 18 copies. It has crept up the lower branch, and it is still off.
3. *The signal is 8.* The lower branch ended at 7.2. There is no state of rest near the cell any more, so the number grows until it meets the upper branch at 144 copies. The cell is on.
4. *The signal goes back to 6.* The cell was off at this signal in step 2. Now it is at 134 copies and stays on.
5. *The signal is 3.* The cell is at 110 copies, still on.
6. *The signal is 2.* The upper branch ended at 2.4. The number falls until it meets the lower branch at 4 copies. The cell is off, and the round is closed.

::: figure fig:f5-07-walk-strip {fig=f5-07-walk-strip width=1 alt="Six small graphs of the copies against the signal. In each the same curve runs right at the bottom, folds back to the left as a dashed line and runs right again at the top. A dot marks the cell. It is at the bottom at the signals 2 and 6, jumps to the top at 8, stays at the top at 6 and 3, and falls to the bottom at 2."}
The walk of the weaker loop, with made-up numbers. Solid lines are stable states and the dashed part is not stable. Compare (b) and (d): the same signal and two states.
:::
:::

::: definition def:f5-07-hysteresis (Hysteresis) {lean="none: a definition in words; no formal statement is made"}
**Hysteresis** is the behaviour of a system whose state depends on its past as well as on the conditions now. A condition is raised slowly and then lowered slowly: the system changes over at one value on the way up and at another on the way down.
:::

The definition needs the word *slowly*. Any system that takes time to answer lags behind a fast change, with or without a loop. This gives a false hysteresis [@scheffer2003]. The test is to wait longer at each step. If the two ways move together, it was a lag. If they stay apart however long you wait, it is hysteresis.

## A weak loop and a strong loop

Go back to the loop of @sec:two-stable-states-of-a-switch with the ceiling of 125. Put it into @eq:f5-07-gap. The way up ends at a signal of 5.2. The way down would end at about $-14$, and a signal cannot be less than nothing. So this cell goes on at 5.2 and never goes off. @fig:f5-07-weak-strong shows both cells.

::: figure fig:f5-07-weak-strong {fig=f5-07-weak-strong width=1 alt="Two graphs of copies in the cell against the signal, from minus 15 to 12 copies per hour. The part below zero is shaded and marked not possible. Panel a, weak loop: the folded curve turns at 7.2, with an arrow up, and at 2.4, with an arrow down. Panel b, strong loop: it turns at 5.2, with an arrow up, and at minus 14, in the shaded part."}
Two strengths of the loop. (a) The weak loop, $k = 95$, goes on at 7.2 and off at 2.4. (b) The strong loop, $k = 125$, goes on at 5.2. Its way back lies at a signal below zero, so there is none.
:::

This sorts the memories of cells into two kinds. With $q$ between 1.54 and 2 the cell remembers only while a weak signal is left. This is the maintenance concentration of Novick and Weiner: too weak to turn a cell on, and strong enough to keep it on. Without it the memory is lost. With $q$ above 2 the cell remembers without any signal. Below 1.54 the curve has no fold at all, and the cell follows its signal like a doorbell. (The number 1.54 belongs to the exponent 2. An exercise shows where it comes from.)

## The test in living bacteria

::: evidence ev:f5-07-hysteresis (Do the bacteria change over at two different signals?)
*Question.* Does the state of the milk-sugar genes at a middle signal depend on the past of the bacterium?

*Method.* In 2004 Ertugrul Ozbudak and co-workers looked at bacteria with an added gene for a green light, read whenever the milk-sugar genes are read. One group started empty and one full. Both grew for 20 hours in liquids with a fixed strength of TMG and no glucose. Then the light of about 1,000 single bacteria was measured in each liquid [@ozbudak2004].

*Control.* At low and at high signal both groups must agree. They did: below 3 millionths of a mole per litre both were off, and above 30 both were on.

*Result.* Between 3 and 30 the past decided. The signal had to rise above 30 to turn on the empty bacteria, and it had to fall below 3 to turn off the full ones. Empty bacteria that spent the 20 hours in a liquid of 18 had become a mixture of both kinds. A full bacterium shone more than 100 times as brightly as an empty one, and none was seen between.

*Rules out.* A cell that follows its signal by a steep but single curve.

*Open.* The two thresholds are the signals at which fewer than 5 percent of the bacteria were left in their first state after 20 hours. With a longer wait they could lie closer together.
:::

The authors then tested the cause and weakened the loop. Their model said that the two states should vanish when the repressor lowers the making by less than a factor of nine. In normal bacteria the factor was about 170. At 50 the bacteria still had two states. At 5 the light followed the signal step by step. A model that says beforehand where a behaviour stops takes a greater risk than one that only fits it.

All this was seen with TMG, which the bacteria cannot split. With lactose, no sign of two states was found. One explanation is that a full cell also destroys the lactose, which adds a negative loop to the positive one. The matter is still debated [@santillan2008]. So the switch is real in the laboratory. How often bacteria use it in a gut is open.

## Walk the loop yourself

::: lab lab:f5-07-walk-the-loop (Walk a switch up and down on paper) {kind=activity kit=kitchen hazard=0 minutes=50 days=1 replicates=2 people=none control="the same walk with a loop so weak that the curve has no fold, where the way up and the way down must agree"}
*Question.* Does a cell with a loop come back on the way on which it went?

*Your prediction.* The signal goes from 0 to 10 and back to 0 in steps of 1. Write down the signal at which you expect the cell to go on, and the one at which it goes off.

::: safety
Nothing in this lab can hurt you. It needs paper, a pencil and a calculator.
:::

*You need.* Kit 0, the kitchen: squared paper, a pencil, a pocket calculator and a small coin.

*Steps.*

1. Complete the table of this section with the two rows that are left, and add the row for 10 copies.
2. Draw the signal across, from 0 to 12, and the copies upwards, from 0 to 160. Mark the points of the table and draw a smooth curve through them, from bottom to top.
3. Put the coin on the curve at signal 0. Move it to signal 1, 2, 3 and so on up to 10. At each signal keep it on the curve, at the place that is nearest along the branch. Where the branch ends, go straight up until you meet the curve again. Write down the copies at each signal.
4. Now lower the signal in the same steps, down to 0. Where the upper branch ends, go straight down.
5. *Control.* Do steps 1 to 4 with a ceiling of 60 copies per hour, where $q = 1.2$. Use 0, 20, 40, 60, 80, 100, 120, 140 and 160 copies.

*From counts to a graph.* Plot the copies on the way up as filled dots and on the way down as open ones, both against the signal. In the weak loop the two rows differ from 3 to 7. In the control each filled dot lies on an open one.

*What could be wrong.* Near a turn of the curve a small error of the pencil moves the jump by one step. Repeat the walk with a fresh curve.

*Next.* The walk hides the time. In a spreadsheet, start with 0 copies and add, for each hour, the signal plus the making less the loss. Give the control cell only two hours at each signal, and its two ways differ too. Wait ten hours at each signal, and they agree again. That is the false hysteresis of a slow answer.

*Cleaning.* Nothing is left to clean.
:::

::: check chk:f5-07-missing-rows
Fill in the two missing rows of the table for 60 and 120 copies. Which of these two states of rest can you find in a flask, and which not?
:::

::: check chk:f5-07-three-cells
Three cells with the weaker loop are in a signal of 5. Before that, the first was in a signal of 1, the second in 9, and the third in 9 and then in 2. All had time to rest each time. Which of them are on?
:::
