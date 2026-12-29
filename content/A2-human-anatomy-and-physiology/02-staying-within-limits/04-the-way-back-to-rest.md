---
title: The way back to rest
---

You ran up the stairs, and now you stand still. Your heart hammers in your ears. After a few minutes you have forgotten it. The load ended in one moment, but your pulse needed time.

## Equal times, equal shares

In the last section the load went on. Now it stops. In @eq:a2-02-loop we set $L = 0$, and only the pull back is left:
$$ \frac{dx}{dt} = -(k + g)\,x. $$ {#eq:a2-02-no-load}

The value comes back at a speed in proportion to the distance that is left. Far away it moves fast, and close to the set point it hardly moves. Each minute takes a share of what is left, and it is the same share each time.

::: proposition prop:a2-02-return-to-rest (The way back to rest)
Let $k + g > 0$, let $x$ change as in @eq:a2-02-no-load, and let $x_0$ be the distance at the moment when the load stops. Then at each later time $t$
$$ x(t) = x_0\,e^{-(k + g)\,t}. $$
So any two spans of time of the same length $s$ leave the same share $e^{-(k + g)\,s}$ of the distance.
:::

::: proof
*Step 1: a product.* Look at the product $z(t) = x(t)\,e^{(k + g)\,t}$. The first factor falls and the second grows. We ask how the product changes.

*Step 2: its rate of change.* By the product rule it is
$$ \frac{dz}{dt} = \frac{dx}{dt}\,e^{(k + g)\,t} + x\,(k + g)\,e^{(k + g)\,t}. $$
Put $dx/dt = -(k + g)\,x$ into the first term. The two terms are now equal in size and opposite in sign. So $dz/dt = 0$.

*Step 3: a constant.* A quantity with the rate of change zero at all times does not change. So $z(t) = z(0) = x_0\,e^{0} = x_0$.

*Step 4: solve.* We have $x(t)\,e^{(k + g)\,t} = x_0$. Multiply by $e^{-(k + g)\,t}$. This gives $x(t) = x_0\,e^{-(k + g)\,t}$.

*Step 5: equal shares.* Compare two moments with the span $s$ between them:
$$ \frac{x(t + s)}{x(t)} = \frac{x_0\,e^{-(k + g)(t + s)}}{x_0\,e^{-(k + g)\,t}} = e^{-(k + g)\,s}, $$
where $x_0$ is not zero. The time $t$ has dropped out. So the share depends on the length of the span and not on when it begins.
:::

A share that is easy to picture is one half. The time in which half of the distance goes is the *half-time*. We find it from $e^{-(k + g)\,t} = 1/2$.

::: example ex:a2-02-five-minutes (Half in five minutes)
*The half-time.* The cyclist stops. In the model of the last section $k = \qty{0.2}{1/h}$ and $g = \qty{7.8}{1/h}$. So
$$ t_{1/2} = \frac{\ln 2}{k + g} = \qty{0.0866}{h}, $$
which is about 5.2 minutes.

*What is left after a quarter of an hour.* With $x_0 = \qty{0.50}{K}$ and $t = \qty{0.25}{h}$,
$$ x = x_0\,e^{-(k + g)\,t} = \qty{0.068}{K}. $$

*A check with halves.* Fifteen minutes are almost three half-times, and three halvings take 0.5 to 0.06.
:::

The same number $k + g$ decides both things: how small the error is under a load, and how fast it goes when the load ends. A loop with a strong answer has a small error *and* a quick way back.

It also decides the way *up*. Let $u = x - x^{*}$ be the distance from the new level under a load. Put $x = u + x^{*}$ into @eq:a2-02-loop. The load and the term $(k + g)\,x^{*}$ cancel, because $x^{*} = L/(k + g)$. What is left is $du/dt = -(k + g)\,u$, the same equation again. So the cyclist is halfway to the new level after 5.2 minutes too. Look at the left curves of @fig:a2-02-error-that-stays: the strong loop is there first. @fig:a2-02-way-back shows the way down.

::: figure fig:a2-02-way-back {fig=a2-02-way-back width=1 alt="Two graphs. Left: distance from rest against time after the load ends, one curve that falls from 100 percent to 50, 25 and 12.5 percent at 1, 2 and 3 half-times, with steps drawn under it. Right: extra heart beats per minute at 0 to 5 minutes after the stairs, made-up counts 48, 29, 19, 13, 10 and 8 as points, with the curve from the first two points. The curve passes below the last three points."}
The way back. Left: each half-time takes half of what is left. Right: extra beats above rest after the stairs, with made-up counts of one person. The curve is drawn from the first two counts, and the later counts lie above it.
:::

## Is the pulse such a value?

With care. The body has no sensor that counts beats. It has sensors for the pressure of the blood, and the heart is one of the effectors [@modell2015]. So the pulse is not a value that is held. It is one of the answers, and you can count it with two fingers.

After a climb several things are out of balance at once: a store in the muscles, the carbon dioxide in the blood, the warmth of the body. Each goes back at its own speed. So we should not expect one perfect curve.

::: evidence ev:a2-02-one-curve (Does the pulse come back along one curve?)
*Question.* After the stairs, does the distance of the heart rate from rest fall by equal shares?

*Method.* Daivaras Sokas and co-workers asked 54 healthy volunteers with a mean age of about 25 years to climb 96 stairs. They climbed at three paces, and then stood still for five minutes. The authors fitted one curve of the form $e^{-t/\tau}$ to each fall [@sokas2019].

*Control.* Each person climbed at all three paces, so the paces are compared within the same people. The electric signal of the heart was recorded, too.

*Result.* The fit was good enough to use in only 61 to 70 percent of the falls.

*Rules out.* One curve for each person and each climb is too simple. But for more than half of the falls it is a fair first description.

*Open.* In another study, 17 men stepped for eight minutes at a hard pace. After 30 minutes at rest their heart rate had not come back to its value from before [@javorka2002]. So a slow part follows the quick one.
:::

Now it is your turn. In Volume F12, Chapter 12, you may have measured the time in which half of the extra beats go. Is it the same share in each minute?

::: lab lab:a2-02-back-to-rest (Equal shares after the stairs?) {kind=home kit=kitchen hazard=2 minutes=25 days=3 replicates=3 people=self control="the same counts on the same day after two minutes of standing still"}
::: safety
*For whom.* This lab is for people who are well and may exercise. Leave it out if a doctor told you to avoid effort. Leave it out with a disease of the heart or the lungs, with chest pain or a faint in the past, with fever or a cold, in great heat, or soon after an operation. In pregnancy, ask first. You can do the lab on paper with the made-up numbers below.

*Stop at once* and sit down if you feel pain, dizziness or short breath beyond what you expected, and tell somebody. If pain in the chest does not pass or breathing stays hard, call the emergency number (115 in Viet Nam) [@nhs2026heartattack].

*On the stairs.* Go at a pace at which you could still talk. Use a dry, well lit staircase, wear shoes and keep a hand on the rail. Do not hold your breath. A child does this only beside an adult.

This is not a medical test. No number in it says that a heart is healthy or ill.
:::

*Question.* Does each minute take the same share of the extra beats and of the extra breaths?

*Your prediction.* How much of the extra beats is left after one minute, and how much of *that* after one more?

*You need.* Stairs with a rail, a chair, a clock with seconds, paper, and a helper who counts your breaths if possible.

*Steps.*

1. Sit still for five minutes. Count your pulse at the wrist for 30 seconds and double it [@medlineplus2025pulse]. Then count your breaths for one minute.
2. *The control.* Stand still for two minutes. Sit down and count as in step 4.
3. Walk up and down the stairs for two minutes at a steady pace. If stairs are not for you, lift your arms in turn in the chair.
4. Sit down. Count the pulse for 15 seconds at 0, 1, 2, 3, 4 and 5 minutes, and multiply by four. Between the counts, the helper counts your breaths for 30 seconds and doubles them.
5. Take the value at rest away from each count. Then divide each number by the one before it. This is the share that was left after each minute.
6. Do it on three days, and take the mean for each minute.

*A made-up example.* The pulse at rest is 64. The counts after the stairs are 112, 93, 83, 77, 74 and 72.

| Minute | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Extra beats | 48 | 29 | 19 | 13 | 10 | 8 |
| Share of the minute before | | 0.60 | 0.66 | 0.68 | 0.77 | 0.80 |

*From numbers to an answer.* If the proposition held, the last row would have the same number in each place. Here it grows: the first minutes take a larger share than the later ones. A quick process fades first, and a slow one stays. Then do the same for your breaths. Which of the two comes back sooner?

*What could be wrong.* One beat missed in 15 seconds is four beats in a minute. When 8 extra beats are left, this is half of them. So trust the first shares more than the last.
:::

::: example ex:a2-02-predict-minute-three (From two counts to a third)
In the made-up example $b_0 = \qty{48}{1/min}$ extra beats are there at the start and $b_1 = \qty{29}{1/min}$ after $s = \qty{1.0}{min}$.

*The rate.* The proposition says that the share left is $b_1/b_0$, and that it is $e^{-r s}$. So
$$ r = \frac{\ln(b_0/b_1)}{s} = \qty{0.504}{1/min}. $$

*The forecast.* After $t = \qty{3.0}{min}$ the proposition expects
$$ b = b_0\,e^{-r t} = \qty{10.6}{1/min}. $$

*The count.* It was 13. The difference of 2.4 is less than one missed beat in 15 seconds. But at 4 and 5 minutes the counts are 10 and 8, and the forecast is 6.4 and 3.9. The gap has the same sign each time, and this points to a second, slower process.
:::

::: check chk:a2-02-three-halves
A distance has a half-time of 4 minutes. How much of it is left after 12 minutes? After how many minutes is less than 1 percent left?
:::

So far each answer pushed against its cause. There are moments in a life when the body does the opposite.
