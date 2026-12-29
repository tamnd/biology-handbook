---
title: Exercises
---

"The three rules" are @eq:f5-15-timer, @eq:f5-15-sizer and @eq:f5-15-adder. At 37 °C take $c = 2.155$, $S = 4.55$ µm, $\Delta = 2.44$ µm and $f = 0.464$. Say in words what you expect before you compute.

::: exercise exr:f5-15-duckweed-residuals {level=1 kind=computation}
Duckweed covers 10, 13, 17, 22 and 29 square decimetres of a tub on days 0 to 4. (The numbers are made up.) The line of least squares is: area $= 8.8 + 4.7 \times$ day.

1. Find the five residuals and draw them against the day.
2. Which of the four shapes do you see, and what does it say about growth in a straight line?
:::

::: exercise exr:f5-15-could-it-fail {level=1 kind=context}
Which of these agreements are tests, and which could not fail?

1. A line of least squares has the same mean as the data.
2. A clock model fitted at 37 °C gives the mean length at division at 37 °C.
3. The adder, fitted to two means, gives the way back of cells born too long.
4. A rule with five parameters passes through five measured points.
:::

::: exercise exr:f5-15-short-birth {level=1 kind=computation}
A cell at 37 °C is born 1.50 µm long. Find its length at division and the length of the followed daughter at birth, for each of the three rules.
:::

::: exercise exr:f5-15-match-the-repair {level=1 kind=context}
Four residual plots show (a) a fan, (b) a bowl, (c) a level band, and (d) signs that stay plus for a whole morning and minus for a whole afternoon. For each choose what to do first: change the bend of the curve; look at the instrument and the room; give the large values less weight; look for a test of another kind.
:::

::: exercise exr:f5-15-day-of-cover {level=1 kind=computation}
Duckweed grows by the exponential rule. The day on which a pond is covered is $t = \ln(A/A_0)/r$, with $A = 1000$ m² the area of the pond, $A_0 = 1$ m² the area on day 0, and $r = 0.20$ per day.

1. Find the day.
2. Raise $r$ by 1 percent, then $A_0$ by 1 percent, and find the day again each time.
3. Give the two sensitivities. Which number should be measured with more care?
:::

::: exercise exr:f5-15-colder-rods {level=2 kind=data}
At 27 °C the best timer has $c = 2.170$ and the best adder $\Delta = 1.994$ µm. Five of the ten groups are:

| Group | 1 | 3 | 5 | 8 | 10 |
| --- | --- | --- | --- | --- | --- |
| Birth (µm) | 1.31 | 1.52 | 1.62 | 1.82 | 2.43 |
| Division (µm) | 3.34 | 3.51 | 3.64 | 3.76 | 4.47 |

1. Find the residuals of both rules.
2. Compare them with those at 37 °C. Does the verdict stand?
:::

::: exercise exr:f5-15-one-family {level=2 kind=derivation}
All three rules are cases of one line: $L_d = a L_b + b$.

1. Give $a$ and $b$ for the timer, the sizer and the adder.
2. The followed daughter gets the share $f$. Find the fixed point of the length at birth and the factor by which a gap shrinks in one generation.
3. For which $a$ is the length held steady? What does this say about the timer?
4. The measured slope at 37 °C is $a = 0.93$. By what factor does a gap shrink, and how does this compare with the adder?
:::

::: exercise exr:f5-15-outline {level=2 kind=derivation}
The outline round each cell adds a constant length $m$ to each measured length.

1. The true lengths follow the adder. Show that the measured lengths follow it too, with the same $\Delta$.
2. The true lengths follow the timer with the factor $c$. Which line do the measured lengths follow?
3. Can such a constant turn a true timer into a measured slope of 0.93?
:::

::: exercise exr:f5-15-how-many-rods {level=2 kind=estimation}
You want to tell the adder from the sizer by the daughters of cells that were born 3.33 µm long. Single daughters scatter with a standard deviation of about 0.67 µm.

1. How far apart are the forecasts of the two rules for the first daughter?
2. The mean of $n$ daughters scatters by $0.67/\sqrt{n}$ µm. How many daughters do you need for a gap of four times this scatter?
3. How many to see a gap of 0.05 µm in the same way, which is the gap between the adder and the measured mean?
:::

::: exercise exr:f5-15-lakes {level=2 kind=context}
A model gives the length of a fish from its age. It has been fitted to 500 fish from five lakes, 100 from each. The authors put aside 50 fish by lot, and the model does well on them. They write: "The model holds for lakes."

1. What does their test show?
2. How would you split the same 500 fish to test the sentence?
3. Why will the miss of your test probably be larger, and why is it the honest one?
:::

::: exercise exr:f5-15-nine-cells {level=2 kind=computation}
Nine made-up cells follow the adder with a mean of 2.4 µm. Three births, of 1.7, 2.1 and 2.5 µm, occur with each of three added lengths, 1.8, 2.4 and 3.0 µm.

1. Write down the nine lengths at division.
2. Sort the cells by birth into three groups of three. Find the mean added length of each group.
3. Sort them by the length at division into three groups of three. Find the mean added length again. What went wrong?
:::

::: exercise exr:f5-15-tub-slows-down {level=2 kind=context}
Duckweed in a tub slows down after two weeks. One person says that the plants shade and crowd each other. Another says that the food in the water is used up.

1. Both ideas fit the same curve. List three things that you could change or measure, and fill in a table of what each idea foretells.
2. Which line would you choose, and what is the control?
3. Which result would refute each idea? Which result would refute neither?
:::

::: exercise exr:f5-15-steady-spread {level=3 kind=derivation}
In the adder with chance, $L_b(n+1) = f\,(L_b(n) + \Delta)$ plus a chance error with the mean 0 and the variance $v$. The error does not depend on the length at birth.

1. Show that the variance of the length at birth settles at $v/(1 - f^2)$. (For independent errors variances add, and the variance of $f$ times a number is $f^2$ times its variance.)
2. The measured error of the next birth has a standard deviation of 0.335 µm at 37 °C. Which standard deviation of the length at birth does the adder give? The measured one is 0.382 µm.
3. Why does the same sum give no answer for the timer?
:::

::: exercise exr:f5-15-run-the-rules {level=3 kind=computation}
Use a spreadsheet. Let 100 lineages start at 2.11 µm. In each generation draw a chance error for the length at division, with the mean 0 and a standard deviation of 0.6 µm for the adder. For the timer, multiply by $e^{x}$, where $x$ is a chance number with the mean 0 and a standard deviation of 0.157. Run 70 generations.

1. Plot the shortest and the longest birth of each generation for both rules.
2. Compare with the measured range in generation 69, from 1.49 to 3.70 µm.
3. Some rows of the timer end far outside. Is one such run enough to reject the timer?
:::

::: exercise exr:f5-15-swinging-store {level=3 kind=derivation}
In a cell with a division store the added length takes turns: $\Delta_1$ in one generation, $\Delta_2$ in the next, and so on. The daughter gets half of the length.

1. Find the two lengths at birth between which the lineage settles.
2. Put in $\Delta_1 = 2.2$ µm and $\Delta_2 = 1.8$ µm. By how many percent does the length at birth swing about its mean, when the added length swings by 10 percent?
3. Why did the experiment of @ev:f5-15-swinging-supply use a slower swing, with a period of about four generations?
:::
