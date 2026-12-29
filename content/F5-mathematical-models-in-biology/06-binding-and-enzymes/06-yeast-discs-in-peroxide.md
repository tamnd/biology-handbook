---
title: Yeast discs in peroxide
---

Put a small round of paper with yeast into a glass of peroxide, and it sinks. Then it begins to fizz. Bubbles of oxygen catch in the fibres, and the disc floats up like a tiny balloon. That is a clock for an enzyme. The disc rises when it has caught a certain amount of gas. If this amount is the same each time, then twice the speed means half the time. So $1/t$ is a measure of the rate. In Volume F2 you saw yeast foam in peroxide, and at low strength the rate followed the strength. Does it bend at a higher one?

## A straight line for a bent curve

It is hard to judge by eye how a curve bends. Take @eq:f5-06-mm, turn both sides upside down, and multiply by $S$:

$$ \frac{1}{v} = \frac{K_\mathrm{M} + S}{V_\mathrm{max}\,S} \qquad\Longrightarrow\qquad \frac{S}{v} = \frac{K_\mathrm{M}}{V_\mathrm{max}} + \frac{1}{V_\mathrm{max}}\,S. $$ {#eq:f5-06-hanes}

With $v = 1/t$ the left side is $S$ times $t$. So draw strength times time against the strength. If the model holds, the points lie on a line. Its slope is $1/V_\mathrm{max}$. Its foot is $K_\mathrm{M}/V_\mathrm{max}$, so the foot divided by the slope is $K_\mathrm{M}$.

::: example ex:f5-06-flinn (Four times from a printed sheet)
A sheet for teachers gives sample times for paper soaked in catalase [@flinn2016]: 8, 11, 18 and 31 seconds in peroxide of 2, 1, 0.5 and 0.24 percent. Strength times time gives $2 \times 8 = 16$, $1 \times 11 = 11$, $0.5 \times 18 = 9$ and $0.24 \times 31 = 7.4$. On graph paper these four lie close to a line with the foot 6.4 and the slope 4.8. So $V_\mathrm{max}$ is $1/4.8 = 0.21$ per second, and $K_\mathrm{M}$ is $6.4/4.8 = 1.3$, in percent. *Test.* At 1 percent the curve says $0.21 \times 1/(1.3 + 1) = 0.091$ per second. That is 11 seconds, as on the sheet.
:::

In mol/L, 1.3 percent is about 0.4, four times the half point of free yeast catalase. One suspect is the paper: the peroxide must first find its way into the fibres.

## Your turn

::: lab lab:f5-06-yeast-and-peroxide (Does the speed of yeast bend?) {kind=home kit=extras adult=true hazard=2 minutes=75 replicates=5 people=none organisms="saccharomyces-cerevisiae" control="discs with yeast in plain water, and discs with plain water in 3 percent peroxide"}
*Question.* How does the speed at which yeast makes oxygen depend on the strength of the peroxide? Is it a straight line, or a curve that bends?

*Your prediction.* A disc rises in 30 seconds in peroxide of 0.25 percent. Write down the time that you expect at 3 percent if the rate follows the strength.

::: safety
Use only 3 percent peroxide, the strength that a pharmacy sells. Stronger peroxide burns skin and eyes. Wear goggles for the whole lab, and gloves if you have them. Leave each glass open: the gas must get out, and a closed vessel can burst. Never mix peroxide with vinegar, bleach or another cleaner. Eat and drink nothing from the lab. An adult pours the peroxide.
:::

*You need.* About \qty{200}{mL} of 3 percent hydrogen peroxide, a packet of dried baker's yeast, tap water. Six equal small glasses, coffee filters, a hole punch, a kitchen syringe or measuring spoons, tweezers, a watch, goggles, graph paper.

*Steps.*

1. Punch 60 discs from coffee filters. Stir one level teaspoon of dried yeast into \qty{100}{mL} of lukewarm water. Wait ten minutes, and stir again before each use.
2. Fill the six glasses to the same height, \qty{60}{mL} each, with peroxide and water: 60 and 0, 40 and 20, 20 and 40, 10 and 50, 5 and 55, 0 and 60. The strengths are 3, 2, 1, 0.5, 0.25 and 0 percent. Label them.
3. Leave all glasses and the yeast in the same room for ten minutes, so that they have one temperature.
4. Dip a disc in the yeast for five seconds. Touch it once to the rim to drain it. Hold it with the tweezers at the bottom of a glass, let go, and start the watch.
5. Stop when the disc touches the surface. Take it out at once. If it does not rise in two minutes, write "more than 120".
6. Do one disc in each glass, in an order that you draw by lot. That is one round. Do five rounds, with a new order each time.
7. For the second control, dip three discs in plain water and put them in the 3 percent glass.

*From times to a rate.* For each glass take the median of the five times. Compute one divided by it, and then the strength times it. Draw both against the strength. Read the foot and the slope of the line.

*Simulated data.* No one has done this lab yet with our kit. The numbers here and in @fig:f5-06-disc-lab are simulated: the curve of @ex:f5-06-flinn with a scatter of about 10 percent.

| Strength (percent) | Median time (s) | 1 / time (1/s) | Strength times time |
| ---: | ---: | ---: | ---: |
| 3 | 7.0 | 0.143 | 21.0 |
| 2 | 8.0 | 0.125 | 16.0 |
| 1 | 10.9 | 0.092 | 10.9 |
| 0.5 | 18.0 | 0.056 | 9.0 |
| 0.25 | 31.8 | 0.031 | 8.0 |
| 0 | more than 120 | 0 | |

The line through the five points has the foot 6.5 and the slope 4.8. That gives a $K_\mathrm{M}$ of $6.5/4.8 = 1.4$ percent, where 1.33 went into the simulation.

*What could be wrong.* A disc may turn on its edge or stick to the glass: leave it out only by a rule that you wrote down before. Strong peroxide harms the enzyme.

*Cleaning.* Pour the rest of the glasses into the sink with much water. Discs and coffee filters go in the bin. The yeast goes down the sink with water, or on the compost. Wash the glasses and your hands. Do not drink from them on the same day.
:::

::: figure fig:f5-06-disc-lab {fig=f5-06-disc-lab width=1 alt="a: a glass at three moments, with a paper disc at the bottom, half way up with bubbles, and at the surface. b: one divided by time against strength, 0 to 3 percent, with five dots, a curve that bends and a dashed straight line. c: strength times time against strength, with five dots near a line that starts at 6.5."}
The disc as a clock. (a) A disc sinks, fizzes and rises (drawing). (b) One divided by the time against the strength; dots are simulated data. Dashed: a rate that follows the strength. (c) Strength times time, with the line of the model.
:::

What have you shown when the points lie on the line? The numbers *allow* a model with two parameters. You have not seen a pair of enzyme and peroxide. Catalase in fact works in two steps, with one peroxide in each [@switala2002]. Another model may bend in the same way.

::: check chk:f5-06-disc-rate
A disc rises in 10 seconds in one glass and in 25 seconds in another. By what factor do the rates differ? What do you assume when you say so?
:::

::: check chk:f5-06-half-the-yeast
You use half as much yeast. What does the model say about the times, about $V_\mathrm{max}$ and about $K_\mathrm{M}$?
:::
