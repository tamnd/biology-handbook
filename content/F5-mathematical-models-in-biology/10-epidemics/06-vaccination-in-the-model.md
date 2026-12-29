---
title: Vaccination in the model
---

Go back to the made-up school on the day before the outbreak. A vaccine has reached some of the people. A person whom it protects has never been ill, but for the model one thing counts: nobody can infect them. So they do not start in the box $S$, but on the side of the recovered. A [[vaccine>]] makes the box $S$ smaller without an illness.

You know what the size of $S$ decides. If $S$ is below $N/R_0$ on the first day, no outbreak grows. Call the share of immune people at the start $v$. Then $S$ is $(1 - v)N$, and the condition $(1 - v)N < N/R_0$ gives

$$ v > 1 - \frac{1}{R_0}. $$

For $R_0 = 2$ this is one half. Above it the disease can still make a few people ill, but each case leaves less than one behind, and the chain breaks off. The people who are *not* immune are then protected too, by the immune people around them. This is [[herd-immunity>]]: a wall that the others build. @fig:f5-10-immune-share draws the condition.

::: figure fig:f5-10-immune-share {fig=f5-10-immune-share width=1 alt="Panel a: immune share at the threshold against R nought from 1 to 20. The curve starts at 0, passes 0.50 at 2, 0.80 at 5, 0.92 at 12 and 0.94 at 18. A band from 12 to 18 is named measles, value often cited. Panel b: share of all people infected against the share immune at the start, for R nought 2. The solid curve falls from 0.80 at 0 to 0.36 at 0.3 and to 0 at 0.5. A dashed straight line, only the immune are spared, falls from 0.80 to 0 at 1. The gap between the lines is named protected by others."}
(a) The share that must be immune so that an outbreak cannot grow. (b) What a share below the threshold does, for $R_0 = 2$. Without protection by others the dashed line would hold.
:::

::: example ex:f5-10-indirect (Three out of ten)
Let 30 percent of the school be immune at the start, and $R_0 = 2$. For the other 70 percent the outbreak behaves as if $R_0$ were $0.7 \times 2 = 1.4$. The equation of the final size, $z = 1 - e^{-1.4 z}$, gives 0.51 for them. Of all 1,000 people, $0.7 \times 0.51 = 0.36$ are infected, or 360.

Without any immunity it was 797. Of the 300 immune people about 239 would have been ill, so 239 cases fewer is what they save for themselves. The fall is 439. The other 200 cases are saved among people who are *not* immune.
:::

Here is the answer to the third question of Predict: three tenths immune, and more than half of the cases gone.

## Measles

Measles passes easily from person to person. Values of $R_0$ from 12 to 18 have been cited in textbooks for decades. Reviews of the measured values found a much wider spread, from place to place and from method to method [@guerra2017; @fu2026]. This is no scandal. $R_0$ belongs to a disease *in a population*, with its schools and its homes, and not to a germ in a tube.

Take 15 as an example. The model asks for $1 - 1/15 = 0.933$, so more than 93 percent must be immune. A vaccine does not protect every single person. In the United States the public health service gives 97 percent for two doses against measles, and 93 percent for one [@cdcmeaslesvaccine]. If 97 of 100 vaccinated people are protected, the share to vaccinate is $0.933/0.97 = 0.962$. With one dose it would be $0.933/0.93 = 1.004$, more than everybody. In this model one dose for each child cannot stop a disease with $R_0 = 15$, and two can.

Do not take these numbers as a rule for a real country. The formula rests on even mixing. If the people who are not immune live close together, in one village or one school, an outbreak can grow there although the country as a whole is above the line [@fine2011].

What happened in the world? In England and Wales doctors reported about 412,000 cases of measles a year, on average, from 1958 to 1967. The vaccine came in 1968, and a second one, against measles, mumps and rubella together, in 1988 [@govukvaccines]. From 1990 to 1999 the reports were about 8,200 a year, fifty times fewer [@ukhsameasles]. You will see the whole record in the next section, with a surprise in it.

::: check chk:f5-10-share-needed
A disease has $R_0 = 4$. Which share must be immune? Which share must be vaccinated, if the vaccine protects 90 of 100 people?
:::

::: check chk:f5-10-not-wasted
A town with $R_0 = 2$ reaches an immune share of 40 percent and not the 50 that it wanted. "Then it was all for nothing," says a member of the council. Use @fig:f5-10-immune-share (b) to answer.
:::
