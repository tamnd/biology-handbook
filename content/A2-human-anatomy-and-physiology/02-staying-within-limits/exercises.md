---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:a2-02-light-in-the-eye {level=1 kind=context}
Somebody switches on a bright lamp. The pupil of your eye gets narrower within a second, and less light falls on the back of the eye.

1. Name the condition, the sensor, the effector and the answer.
2. Is the sign negative or positive? Use the question about a small push.
:::

::: exercise exr:a2-02-signs {level=1 kind=context}
Give the sign of each loop. Say in one sentence what a small push does.

1. A microphone stands in front of its own loudspeaker and starts to howl.
2. A cistern fills, a float rises with the water, and the float closes the valve.
3. Snow melts on a mountain, dark rock appears, the rock warms in the sun, and more snow melts.
4. The blood holds a little too much carbon dioxide. You breathe more, and more of it leaves.
:::

::: exercise exr:a2-02-halves {level=1 kind=computation}
A loop has a half-time of 6 minutes. The distance from the set point is \qty{0.80}{°C} at the moment when the load stops.

1. What is the distance after 6, 12, 18 and 24 minutes?
2. After which of these times is it below 0.1 °C for the first time?
3. What is $k + g$ for each minute?
:::

::: exercise exr:a2-02-who-is-compared {level=1 kind=context}
What is wrong or missing in each sentence?

1. "The reference interval is 3 to 7." (Nothing else is said.)
2. "Your value lies inside the limits, so you are healthy."
3. "Five percent of healthy people are ill, because they lie outside."
4. "We made our limits from the results of all patients in the hospital last week."
:::

::: exercise exr:a2-02-swing-of-a-day {level=2 kind=data}
Mean core temperature of 16 men who lay in bed, from the open data of Mendt and co-workers [@mendt2021]. Each number is our mean over one hour.

| Hour begins at | 0 | 4 | 8 | 12 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| Day 7 (°C) | 36.78 | 36.32 | 36.65 | 37.04 | 37.22 | 37.17 |
| Day 49 (°C) | 36.70 | 36.33 | 36.53 | 37.04 | 37.13 | 37.13 |

1. In which of the five gaps does the temperature climb fastest on day 7? Give the climb for each hour.
2. Compare the two days. What is the largest difference between them in this table?
3. The standard deviation between the men was between 0.1 and 0.3 °C. What does this say about your answer to part 2?
4. A person has 37.1 °C at 4 in the morning. Why does the same number mean something else at 4 in the afternoon?
:::

::: exercise exr:a2-02-tenth-of-a-morning {level=2 kind=data}
Use the table of Mackowiak and co-workers in @sec:what-normal-means.

1. At 8 in the morning there were 144 readings. About how many of them lay outside the range from 35.7 to 37.2 °C?
2. A healthy person reads 37.3 °C. At which hours of the table does this lie outside the range?
3. The six ranges hold the middle 90 percent. Would a range for 95 percent be wider or narrower?
:::

::: exercise exr:a2-02-a-loop-to-order {level=2 kind=computation}
A model body has the leak $k = \qty{0.2}{1/h}$. The load is \qty{6}{K/h}. The distance at rest must not be larger than \qty{0.40}{K}.

1. How large must the answer $g$ be at least?
2. What is the half-time of this loop after the load has stopped?
3. A heat wave halves the answer, because sweat evaporates badly in wet air. What is the new distance at rest?
:::

::: exercise exr:a2-02-flask-for-size {level=2 kind=estimation}
Was Fordyce cool only because a person is larger than a flask? The report gives neither the size of the flask nor the time, so we assume some numbers. The flask holds \qty{0.3}{kg} of water. In air of 54 °C it warms from 37.8 to 50 °C in 15 minutes.

1. The gap between water and air shrinks. What is it at the start and after 15 minutes? Calculate the leak $k$ for each minute.
2. The leak goes with one over the width of a body, and so with $m^{-1/3}$. Estimate $k$ for a person of 73 kg.
3. By how much would such a body warm up in 15 minutes if it did nothing against the heat?
4. Compare with what Fordyce read. What do you conclude?
:::

::: exercise exr:a2-02-plan-a-comparison {level=2 kind=context}
Your class asks a question: does the pulse of people who play sport each week come back faster after the stairs? There are 30 pupils who are well and want to take part.

1. Plan the comparison: groups, what is equal, what is measured, who counts.
2. The sporty pupils may start from fewer extra beats. How can you compare the way back all the same?
3. The sporty pupils come back faster. Does this show that sport is the cause? Name another explanation, and a plan that would decide.
4. Write the safety line for the class.
:::

::: exercise exr:a2-02-how-many-tests {level=2 kind=computation}
Each test marks 5 percent of healthy people. Assume that the tests do not depend on each other.

1. A sheet has 12 tests. What is the chance that a healthy person has at least one mark?
2. From how many tests on is a mark more likely than a clean sheet?
:::

::: exercise exr:a2-02-judge-the-wristband {level=2 kind=context}
An advert says: "Our wristband knows you better than you do! It read 36.2 °C at 6 in the morning. That is 0.8 degrees below normal! Your body is out of balance. Our tea brings you back to 37.0 °C and keeps you there all day."

Find four mistakes. Use a fact from this chapter against each of them.
:::

::: exercise exr:a2-02-too-strong {level=3 kind=derivation}
Take the steps of @ex:a2-02-three-minutes, but let the answer take away $a$ times the distance. So the new distance is $x + 0.2 - a\,x$, and all numbers are in °C.

1. Start at zero. Calculate six steps for $a = 0.4$, for $a = 1.5$ and for $a = 2.1$, and draw the three rows of points in one graph.
2. Show that the distance at rest is $0.2/a$.
3. Let $u$ be the distance from this rest value. Show that $u$ is multiplied by $1 - a$ in each step.
4. For which $a$ do the swings die away, and for which do they grow? What does this say about a loop that answers strongly to old news?
:::

::: exercise exr:a2-02-the-way-up {level=3 kind=derivation}
A load starts at $t = 0$ and goes on. The value is at the set point when it starts.

1. Use the substitution of @sec:the-way-back-to-rest to show that $x(t) = x^{*}\,(1 - e^{-(k + g)\,t})$.
2. After how many half-times has the value come to 90 percent of $x^{*}$? And to 99 percent?
3. What is the slope of the curve at $t = 0$? Say in words why neither $k$ nor $g$ stands in it.
:::

::: exercise exr:a2-02-shift-the-clock {level=3 kind=derivation}
The set point of the core moves up slowly in the morning, by $v$ degrees in each hour. No other load acts. The leak and the answer pull the core toward the set point as before, so $k + g$ is the same for both.

1. Let $w$ be the set point minus the core temperature. Explain why $dw/dt = v - (k + g)\,w$.
2. Which equation of the chapter is this? Find the value at which $w$ stays at rest.
3. On day 7 the core climbs by about 0.15 °C in an hour between 7 and 10 in the morning. Take $k + g = 8$ for each hour. How far does the core lie behind its set point?
4. By how many minutes does the core come later than the set point?
:::

::: exercise exr:a2-02-a-week-of-my-own {level=3 kind=data}
A project for people who are well. Take your temperature three times a day for one week: after waking, at noon and before the evening meal. Use one thermometer, in the same place on the body, after ten quiet minutes and with nothing hot or cold before it. Stop the project if you feel ill, and ask a doctor or a nurse if a reading worries you.

1. Write down the hour, the reading, and what you did before.
2. Calculate your mean and your standard deviation for each of the three times.
3. Draw all 21 points against the hour of the day. Compare the slope of your day with the table in @sec:what-normal-means.
4. Make limits from your own mean and standard deviation for the noon value. How many readings would you need before you trust them? What do your limits not tell you?
:::
