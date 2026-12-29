---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Say each equation in words before you compute with it. Numbers without a source are made up for the exercise.

::: exercise exr:f5-03-words-to-terms {level=1 kind=context}
Write the rate equation for each story, and say which letter stands for what.

1. A bakery puts 40 loaves on the shelf in each hour, and the loaves on the shelf are sold at the rate of a third per hour.
2. Bacteria in fresh broth divide, and each one also has a small constant chance to die.
3. A hospital store gives out 25 boxes of gloves in each day. Nothing comes in.
:::

::: exercise exr:f5-03-read-half-life {level=1 kind=data}
A substance in the blood of one person was measured each two hours. The first samples are missing.

| Hour | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| Concentration, mg/L | 6.0 | 4.8 | 3.8 | 3.1 | 2.4 |

Is this decay by equal shares? Find the half-life. What does the law give for hour 0, and why should you not trust this value?
:::

::: exercise exr:f5-03-spot-the-unit {level=1 kind=context}
In the equation $dN/dt = r\,N - m$ the letter $N$ counts fish in a pond and $t$ is in weeks. Which units have $r$ and $m$? A friend measures $r = 0.02$ per day and puts this number into the equation as it stands. What is the right value?
:::

::: exercise exr:f5-03-reading-room {level=1 kind=estimation}
You count 90 readers in a library. At the door 30 people come in during one hour, and about as many go out. How long does a reader stay on average? On which assumption does your answer rest?
:::

::: exercise exr:f5-03-shrinking-steps {level=2 kind=computation}
A stock of 100 units decays with $g = 0.2$ per hour.

1. Compute the amount after five hours with one step of 5 hours, with two steps of 2.5 hours and with five steps of one hour. Compare with the solution of the equation.
2. What does one step of ten hours give for the amount after ten hours? What does this say about steps?
:::

::: exercise exr:f5-03-two-people {level=2 kind=estimation}
Two people have the same concentration of caffeine at noon. Their half-lives are 3.5 hours and 6.0 hours.

1. How much of the start is left in each at midnight, and by what factor do the two differ?
2. The half-lives differ by a factor of 1.7. Why is the other factor larger, and what is it after 24 hours?
:::

::: exercise exr:f5-03-outer-eggs {level=2 kind=data}
In another arrangement of the group of eight quail eggs, the outer part had these mean shell temperatures in air at 12 °C [@salek2015]:

| Minutes | 0 | 7.8 | 16.3 | 23.4 | 32.9 |
|---|---|---|---|---|---|
| Shell, °C | 33.39 | 28.30 | 22.69 | 19.76 | 17.55 |

1. Find the rate $g$ from the first and the last point, and the time in which the gap halves.
2. Find $g$ for each of the four intervals. Does it go steadily down, as with the lone eggs, or does it jump about?
:::

::: exercise exr:f5-03-design-milk {level=2 kind=context}
A friend says that tea with milk stays warm longer than tea without. Plan a test with two cups and a kitchen thermometer. Name the one thing that you change, what you keep the same, the number that you compare, how often you repeat it, and a result that would show that your friend is wrong.
:::

::: exercise exr:f5-03-judge-page {level=2 kind=context}
A web page says: "Caffeine has a half-life of 5.7 hours, so it is out of your body after 11.4 hours. If it stays longer, your liver is ill." Judge both sentences.
:::

::: exercise exr:f5-03-lake {level=2 kind=estimation}
A small lake holds 2,000,000 cubic metres of water. A river brings 50,000 cubic metres in each day, and as much flows out. Salt got into the lake once and is well mixed.

1. Write the rate equation for the amount of salt and find $g$.
2. How long does it take until half of the salt is gone, and until 5 percent is left?
3. Name one thing about a real lake that makes the time longer.
:::

::: exercise exr:f5-03-straight-fall {level=2 kind=data}
The blood alcohol of one adult was measured in each hour, in milligrams per 100 millilitres: 80, 66, 52, 38, 24.

1. Which law does this follow?
2. Someone uses only the first two values, assumes equal shares and predicts the value after four hours. What do they get?
3. The next value is measured as 12 and not 10. Give a reason from this chapter.
:::

::: exercise exr:f5-03-two-ways-out {level=2 kind=derivation}
A substance leaves the blood in two ways at once: each molecule at the rate $g_1$ through the liver and at the rate $g_2$ through the kidneys.

1. Show that the substance decays by equal shares.
2. With the liver as the only way out, the half-life would be 6 hours. With the kidneys as the only way, it would be 3 hours. Find the half-life with both, and say why it is not the mean of the two.
:::

::: exercise exr:f5-03-mean-stay-proof {level=3 kind=derivation}
Show that under decay by equal shares the mean stay of a molecule is $1/g$. Use the fact that between $t$ and $t + dt$ the share $g\,e^{-g t}\,dt$ of all the molecules leaves, after a stay of $t$. Then explain in words why the mean stay is longer than the half-life.
:::

::: exercise exr:f5-03-below-zero {level=3 kind=derivation}
Change the model of the egrets. Birds still arrive at the constant rate $k$. Now a warden catches the constant number $m$ in each hour and brings them elsewhere, and no bird leaves by itself.

1. Write the equation and solve it.
2. For which values of $k$, $m$ and $x_0$ does the number stay at zero or above for ever?
3. Which condition of @prop:f5-03-never-negative is broken here? Mend the equation in words, so that the promise holds again.
:::

::: exercise exr:f5-03-gut-then-blood {level=3 kind=derivation}
Caffeine starts in the gut, with the amount $a_0$. Each molecule in the gut passes into the blood at the rate $h$, and each molecule in the blood is lost at the rate $g$. Let $a$ be the amount in the gut and $b$ the amount in the blood.

1. Draw the two boxes and write the two rate equations.
2. Solve the first. Then show by differentiation that $b = \dfrac{a_0 h}{h - g}\left(e^{-g t} - e^{-h t}\right)$ solves the second, for $h \ne g$.
3. Take $h = 2$ per hour and $g = 0.12$ per hour. When is the amount in the blood largest, and what share of $a_0$ is it then?
4. Which of the two exponentials do you see on logarithmic paper after some hours?
:::
