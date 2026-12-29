---
title: The top of the wave
---

Day 17 in the school of 1,000. Every sixth bed holds an ill person, and tomorrow, for the first time, more people will get well than fall ill. The head of the school sighs with relief. Is the worst over?

## Why it turns

You know the reason already. The number of ill people grows while $S$ is above $N/R_0$, and $S$ only ever goes down. So there is one moment when $S$ passes the threshold, and that is the peak. In the school $S$ passes 500 on day 17.5, with 158 people ill at once.

Look at what is *not* in this reason. The germ has not become weaker. People have not become careful. Not even a shortage is needed: 500 people can still catch the disease on that day. Each ill person coughs as before, but every second cough now meets somebody who is safe. Half of two is one, so each ill person leaves one new case behind, and the number stands still. @fig:f5-10-outbreak-strip shows the whole course.

::: mechanism mech:f5-10-rise-and-fall (How an outbreak turns and ends)
1. Nearly everybody can catch the disease. Each ill person makes more than one new case, so the inflow of $I$ is wider than its outflow, and $I$ fills.
2. The outbreak uses up susceptible people. When $S$ is down at $N/R_0$, the inflow is as wide as the outflow. This is the peak.
3. Now the inflow is narrower. New cases go on, for many people are ill, but fewer come in than get well.
4. The last ill people recover before they have passed the disease on. $I$ is empty, and some of $S$ is left.

::: figure fig:f5-10-outbreak-strip {fig=f5-10-outbreak-strip width=1 alt="Four panels, each with three boxes S, I and R filled to the height of their number, and two arrows whose width shows the flow. Panel 1, day 5: S 943, I 32, R 24; 15 fall ill per day and 8 recover. Panel 2, day 17.5: S 500, I 158, R 342; 40 and 40. Panel 3, day 25: S 300, I 103, R 598; 15 and 26. Panel 4, day 60: S 200, I 1, R 799; both flows near 0."}
The outbreak in the school of 1,000 people in four steps. The number of each panel is the number of the step. The height of the colour shows how many people are in the box, and the width of an arrow how many move per day.
:::
:::

## After the peak

Now count. At the peak 500 people are still susceptible. At the end, 200 are. So 300 people fall ill *after* the peak, out of 800 in all: more than one in three. Compare this with your second answer of Predict. The outbreak runs past its threshold like a heavy cart that passes the top of the hill. What pushes it on is the crowd in the box $I$, which is at its largest exactly when the turn comes.

Another kind of figure shows this at one look. Forget the days for a moment. Take the number of susceptible people as one axis and the number of ill people as the other, and let the outbreak draw its path between them. Chapter 5, Phase lines and planes, calls such a picture a [[phase-plane]], and @fig:f5-10-phase-path (b) shows ours.

::: figure fig:f5-10-phase-path {fig=f5-10-phase-path width=1 alt="Panel a: S, I and R against days from 0 to 60. S falls from 990 to 200, I rises to 158 on day 17.5 and falls to 0, R rises to 799. Panel b: number ill against number susceptible. Three paths start near the lower right corner, with 990, 800 and 650 susceptible people, and run to the left. Each rises until S is 500, marked by a vertical dashed line, and then falls to the axis, the first one at 200, the second at 274 and the third at 349."}
One outbreak, seen twice. (a) The three numbers against time. (b) The path through the plane of $S$ and $I$; time runs to the left along each path. Three outbreaks with different starts all turn at the threshold and all end on the axis at the bottom, left of the threshold and right of zero.
:::

There is a pattern in the ends: the higher the start stands above the threshold, the further below it the outbreak ends.

The height of the peak matters for something plain: beds, and hands to care for the people in them. A lower and longer wave can be easier to bear than a high and short one, even if it reaches as many people.

::: check chk:f5-10-after-the-peak
In a disease with $R_0 = 4$ in a town of 10,000, how many people are still susceptible at the peak? Can you say from this that most of the infections are over by then?
:::

::: check chk:f5-10-read-the-plane
In @fig:f5-10-phase-path (b), why does no path have a top anywhere else than on the dashed line? Use the equation for $\mathrm{d}I/\mathrm{d}t$.
:::
