---
title: A sensor, a rule and an answer
---

You step out of a warm house on a cold morning. The skin of your face and hands gets cold within seconds. A minute later you shiver. But the temperature of your core has not fallen yet.

## What happened in this minute

Something noticed the cold before the core was cold. In the skin lie the ends of nerve cells that change their signals when they are warmed or cooled, by [[ion-channel|ion channels]] that open at a certain warmth. We call a cell or a nerve ending that turns a condition into a signal a *sensor*. There are more sensors for temperature inside the body, in the spinal cord, in the belly and in the brain.

Their signals meet at the base of the brain, in the *hypothalamus*. This is a small region of the brain, in the middle of the head and above the roof of the mouth. In its front part, the *preoptic area*, signals from the skin and from the core come together. From there, nerve signals run to the vessels of the skin, to the sweat glands, to the muscles and to a kind of fat that makes heat [@morrison2011].

The parts that do something about the temperature are the *effectors*. You have two sets of them, one for each direction.

::: compare cmp:a2-02-cold-and-heat (Answers to cold and to heat)
| | When the core is too cool | When the core is too warm |
| --- | --- | --- |
| Vessels of the skin | get narrower, less warm blood reaches the skin | get wider, more warm blood reaches the skin |
| Muscles | shiver, and make heat | no shivering |
| Sweat glands | almost no sweat | sweat, which takes heat away when it evaporates |
| What you do | coat, hot soup, small and curled up | shade, water, arms and legs stretched out |
| How large it can get | shivering made 4.9 times the heat at rest, in 15 people [@eyolfson2001] | 6 to 8 litres of blood each minute through the skin [@charkoudian2003] |
:::

All the blood that the heart moves at rest is about 5 litres each minute. In strong heat the skin can get more than that, so the heart must beat faster. This is one reason why Fordyce had a pulse of 139 while standing still. Putting on a coat is an answer of the same loop too. For a person in frost it is the strongest answer of all.

## Close the circle

Now put the parts in order, as in @fig:a2-02-loop-strip. The step that makes the difference is the last one.

::: mechanism mech:a2-02-cold-morning (One round of the loop on a cold morning)
1. *Sensors.* Cold air cools the skin, and later perhaps the core. Sensors in the skin and in the core change their signals.
2. *Comparison.* In the hypothalamus the signals are put together. The result is the same as if the body subtracted a wanted value from the measured one. We call the difference the *error*.
3. *Answer.* The nerve signals to the effectors change with the error. The vessels of the skin get narrower, and the muscles shiver.
4. *Back to the start.* Less heat leaves and more is made, so the core warms. The sensors notice this too. The error gets smaller, and with it the answer.

::: figure fig:a2-02-loop-strip {fig=a2-02-loop-strip width=1 alt="A strip of four panels. Each shows the same outline of a head and chest with a round dial, and a mark above the dial for the set point. Panel a: snowflakes, dots on the skin and in the brain mark sensors, and the needle of the dial stands left of the mark. Panel b: the brain is coloured, and so is the wide gap between the needle and the mark. Panel c: thick arrows run from the brain to a narrowed vessel of the skin and to a shivering muscle. Panel d: the needle is close to the mark again, and the arrows are thin."}
One round of the loop. The gap between the needle and the mark is the error. It is large in b and small in d, and the answer shrinks with it. A drawing: the brain holds no dial and no scale.
:::
:::

In the fourth step the answer acts on the thing that called it, and makes it smaller. This is what the word "negative" means here. It is a minus sign and not a judgement.

::: definition def:a2-02-negative-feedback (Negative feedback) {lean="none: a term of physiology"}
In **negative feedback**, a change of a condition causes processes that act against the change. The answer runs back to its own cause and makes it smaller.
:::

::: definition def:a2-02-set-point (Set point) {lean="none: a term of physiology"}
The **set point** of a loop is the value of the condition at which the answers in both directions are in balance. Above it the answers lower the value, and below it they raise it.
:::

Read the second definition with care. It does not say that a number is written down in the brain. The body acts *as if* it compared the core with a set point. How the cells bring this about is disputed. Some think of one comparison, others of several loops side by side, each with its own threshold [@cabanac2006]. The definition holds in both cases.

The set point can move. In a fever it is higher for some hours, and you shiver at 38 °C (Volume F12, Chapter 13, has this case). It also moves with the time of day, as you will see in @sec:what-normal-means.

## A round with numbers

The loop has no pauses, but on paper we can go through it in small steps. Let us take a warm case. The reference man starts to pedal at an easy pace. Let $x$ be the distance of the core from its set point, in °C. At the start $x = 0$.

- The work makes extra heat. By itself, this would warm him by \qty{4}{°C} in an hour, or by 0.2 °C in each three minutes. This is the *load*.
- For each degree above the set point, the answers cool him by \qty{8}{°C} in an hour, or by 0.4 °C in three minutes. So in each step he loses 0.4 of the distance that is there at the start of the step.

::: example ex:a2-02-three-minutes (Seven rounds of three minutes)
In each row, the new distance is the old one, plus 0.2, minus 0.4 times the old one.

| Minutes | $x$ at the start | load | answer | $x$ at the end |
| --- | --- | --- | --- | --- |
| 0 to 3 | 0.000 | +0.200 | 0.000 | 0.200 |
| 3 to 6 | 0.200 | +0.200 | -0.080 | 0.320 |
| 6 to 9 | 0.320 | +0.200 | -0.128 | 0.392 |
| 9 to 12 | 0.392 | +0.200 | -0.157 | 0.435 |
| 12 to 15 | 0.435 | +0.200 | -0.174 | 0.461 |
| 15 to 18 | 0.461 | +0.200 | -0.184 | 0.477 |
| 18 to 21 | 0.477 | +0.200 | -0.191 | 0.486 |

The answer starts at zero and grows with the distance, and the load stays the same. So each step up is smaller than the last. Where does it end? At the distance at which the answer is as large as the load. The answer takes 0.4 of the distance and the load adds 0.2, so this distance is $0.2/0.4 = 0.5$. There he stays, half a degree too warm, for as long as he pedals.
:::

The numbers are round values for a model, but their size is realistic, as the next section will show. The core does not come back to the set point while the load goes on. That is not a fault of our sum. It follows from the rule itself.

## How do we know that such sensors rule the answers?

Some cells notice warmth. Does the body act on what they say? To test this, somebody has to make the cells speak while the body is *not* too warm.

::: evidence ev:a2-02-warm-cells (Do warm-sensitive cells of the brain drive the cooling?)
*Question.* Some nerve cells in the preoptic area send more signals when the brain is warm. Do they cause the cooling, or do they only notice it?

*Method.* Chan Lek Tan and co-workers in the laboratory of Zachary Knight worked with mice, *Mus musculus*. They found a group of such cells by their genes. Through a glass fibre they watched the activity of the cells in awake mice in air from cold to hot. Then they gave the cells a protein that makes them active when blue light falls on them, and switched on the light in mice that were not too warm [@tan2016].

*Control.* Other mice had the same operation and the same light, but their cells carried only a green shining protein that does not answer to light in this way.

*Result.* The signals of the cells grew with the warmth of the air and were at half of their full strength at about \qty{35}{°C}. Cold did not change them. When the light switched the cells on, the tail got up to \qty{6}{°C} warmer within two minutes, because its vessels opened. The heat made in brown fat fell. The core temperature dropped fast. The mice moved to a colder place on a floor with warm and cold ends. In the control mice nothing of this happened.

*Rules out.* The cells do more than notice. Their signal is enough to start several answers together, and even a change of behaviour, in an animal that is not too warm.

*Open.* Mice are small, and the groups had 4 to 7 animals. The place where the comparison is made is not yet clear.
:::

The light tells the brain a lie: "it is hot". The body answers to the signal and not to the air, as we expect of a loop with a sensor in it.

The sensors in the skin speak before the core has changed. So the answer starts early, and the error of the core stays smaller [@romanovsky2014]. This is why you shivered on that morning with a core that was still warm.

::: check chk:a2-02-find-the-parts
A room has a heater with a thermostat. Name the condition, the sensor, the comparison and the effector. Then name one thing that your body can do for its temperature and this room cannot.
:::

::: check chk:a2-02-warm-hands-lie
Somebody sits in a warm room and holds both hands in cold water. What would you expect the vessels in the skin of the feet to do, and what does your answer say about where the comparison is made?
:::

In the table the cyclist ended half a degree too warm. Would a better body end at zero?
