---
title: Two stable states of a switch
---

Picture one bacterium with one protein of interest. The protein helps to make more of itself. Copies also get lost, because the cell grows and shares them between its daughters. When will such a cell be full, when will it be empty, and can it stay between?

We take the shortest loop there is, one box with one arrow back to itself, so that you can calculate it by hand. All its numbers are made up.

## Making against loss, by hand

Two rules fix the model. *Making:* the protein must be there in pairs to help, so few copies help little and many copies help much, up to a ceiling. Chapter 6, Binding and enzymes, gives such a response the form of a [[hill-function]], with the exponent $n = 2$ for pairs. The ceiling is 125 copies per hour, and half of it is reached at 100 copies. *Loss:* half of all copies per hour, as a rate for each copy.

Cover the last three columns, calculate a few rows yourself, and then read the last column from top to bottom.

| Copies $x$ | Made in an hour | Lost in an hour | Change |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 25 | 7.4 | 12.5 | down |
| 50 | 25 | 25 | 0 |
| 75 | 45 | 37.5 | up |
| 100 | 62.5 | 50 | up |
| 150 | 86.5 | 75 | up |
| 200 | 100 | 100 | 0 |
| 250 | 107.8 | 125 | down |

For the row of 75: the making is $125 \times 75^2/(100^2 + 75^2) = 125 \times 0.36 = 45$, and the loss is $0.5 \times 75 = 37.5$.

Three rows have a zero. An empty cell stays empty, because nothing is there to help. A cell with 200 copies makes 100 and loses 100 in each hour. A cell with 50 copies stays too, but look at its neighbours. With 25 copies the number goes down, away from 50. With 75 it goes up, also away from 50. The two outer states pull and the middle one pushes off. @fig:f5-07-three-crossings shows the table as two curves.

::: figure fig:f5-07-three-crossings {fig=f5-07-three-crossings width=0.95 alt="A graph of copies per hour against copies in the cell from 0 to 280. The loss is a dashed straight line from zero. The making is a solid S-shaped curve. They meet at filled points at 0 and 200 and at an open point at 50. A line below the graph has the same points, with arrows that lead away from 50 and towards 0 and 200."}
Making (solid) and loss (dashed) in the model, with made-up numbers. Where the making lies above the loss, the number of copies grows. The line below is the phase line of Chapter 5: filled circles are stable states, and the open circle is not stable.
:::

::: definition def:f5-07-bistability (Bistability) {lean="none: a definition in words; no formal statement is made"}
**Bistability** is the property of a system that has two stable states of rest under the same conditions. Between them lies a border, and the side of the border on which the system starts decides where it ends.
:::

The border is a [[fixed-point]] too, but an unstable one: with the slightest push the cell leaves it. That is the flask of @sec:a-flask-that-says-half: full bacteria, empty bacteria, and almost none between.

## The equation

::: model mod:f5-07-self-switch (A protein that helps to make itself) {lean="none: the assumptions are about living cells; the mathematics is in the derivation below"}
*Assumptions.* One number, the copies $x$, describes the cell. Each copy is lost at the same rate $g$. The protein works in pairs, and the effect on the making is at once. The signal adds the making $s$, which does not depend on $x$. The numbers are so large that $x$ can be treated as smooth.

*Equation.*
$$ \frac{dx}{dt} = s + \frac{k\,x^2}{K_\mathrm{half}^2 + x^2} - g\,x. $$ {#eq:f5-07-switch}
In words: the change is *what the signal makes, and what the protein makes of itself, less what is lost*. Here $k$ is the ceiling of the second making in copies per hour, and $K_\mathrm{half}$ is the number of copies at which it reaches half of $k$.

*Where it fails.* When the making answers with a long delay, and when the cell holds so few copies that chance decides (Chapter 12, Small numbers).
:::

Each term counts copies per hour, so the units agree. For small $x$ the square makes the second term tiny, and the old equation $dx/dt = s - g\,x$ is left.

Now find the states of rest without a table, when the signal is gone, $s = 0$.

::: derivation der:f5-07-three-rests (The three states of rest without a signal) {lean="none: a quadratic equation, solved in full in the text"}
*Step 1. Set the change to zero.* The making must equal the loss:
$$ \frac{k\,x^2}{K_\mathrm{half}^2 + x^2} = g\,x. $$

*Step 2. Take out the state $x = 0$.* It solves the equation, because both sides are zero. For any other state we may divide by $x$:
$$ \frac{k\,x}{K_\mathrm{half}^2 + x^2} = g. $$

*Step 3. Measure in half points.* Let $u = x/K_\mathrm{half}$, a pure number. Put $x = u\,K_\mathrm{half}$ in, cancel one $K_\mathrm{half}$, and divide by $g$:
$$ \frac{q\,u}{1 + u^2} = 1, \qquad q = \frac{k}{g\,K_\mathrm{half}}. $$

*Step 4. Solve.* Multiply by $1 + u^2$ and bring all to one side: $u^2 - q\,u + 1 = 0$. So
$$ u = \frac{q \pm \sqrt{q^2 - 4}}{2}. $$ {#eq:f5-07-quadratic}

*Step 5. Read it.* If $q > 2$, there are two different roots, both above zero, and with $x = 0$ the cell has three states of rest. If $q = 2$, the two roots meet at $u = 1$. If $q < 2$, the root of a negative number appears, so $x = 0$ is the only state of rest.
:::

The number $q$ has a meaning. The product $g\,K_\mathrm{half}$ is what a cell loses per hour at its half point. So $q$ compares the ceiling of the making with this loss. *A memory needs $q$ above 2: at the half point the making, which is $k/2$, must be larger than the loss.* Growth counts here. A cell that grows faster has a larger $g$ and a smaller $q$, and it can lose its memory for that reason.

::: example ex:f5-07-rests (The numbers of the table)
With $k = \qty{125}{1/h}$, $g = \qty{0.5}{1/h}$ and $K_\mathrm{half} = 100$ copies,
$$ q = \frac{k}{g\,K_\mathrm{half}} = \frac{125}{0.5 \times 100} = 2.5. $$
Then $q^2 - 4 = 2.25$, and its root is 1.5. The two values of $u$ are $(2.5 - 1.5)/2 = 0.5$ and $(2.5 + 1.5)/2 = 2$. That is 50 and 200 copies, as in the table.

*A limit to check.* The product of the two roots is 1. When the border goes down, the on state goes up by the same factor.
:::

## Why pairs are needed

Is a positive loop enough? Try the same cell with single copies that help one by one, exponent $n = 1$. The making is $125\,x/(100 + x)$, which is steepest at the start.

| Copies $x$ | Made in an hour | Lost in an hour | Change |
| --- | --- | --- | --- |
| 1 | 1.2 | 0.5 | up |
| 50 | 41.7 | 25 | up |
| 150 | 75 | 75 | 0 |
| 200 | 83.3 | 100 | down |

A single copy is enough to send this cell up to 150. This loop is positive and has no useful memory. For a memory the loss must beat the making at low numbers and lose at higher ones. So the making must start flat and then bend up, like the letter S. Pairs of proteins do this, as does other [[cooperative-binding>]]. *A switch needs a positive loop, and the loop must have a bend.*

## A signal that comes and goes

Now the question of the chapter. The cell is empty. A signal makes 30 copies per hour for some hours and then stops. The numbers below come from @eq:f5-07-switch, solved in small steps by a short computer program of the author.

| Length of the signal | Copies when it ends | Copies 5 hours later | In the end |
| --- | --- | --- | --- |
| 1 h | 26 | 5 | 0 |
| 1.5 h | 39 | 17 | 0 |
| 2 h | 53 | 66 | 200 |
| 4 h | 133 | 180 | 200 |

You do not need the program for the last column. Did the cell pass 50 copies before the signal stopped? If it did, the loop carries it on. If it did not, the loss wins. @fig:f5-07-pulse shows the four cells.

::: figure fig:f5-07-pulse {fig=f5-07-pulse width=0.95 alt="Copies in the cell against hours, from 0 to 20. Four curves rise together from zero and part when their signal ends, after 1, 1.5, 2 and 4 hours. A dotted level marks the border at 50 copies. The first two curves stay below it and fall to zero. The other two pass it and go up to 200."}
The same signal for 1, 1.5, 2 and 4 hours, in the model with made-up numbers. A ring marks the end of each signal. The cell with 2 hours is only a little above the border, so it takes many hours to go up.
:::

So your first prediction has its answer: half an hour decides between nothing and everything. The cell that got two hours stays on for ever in this model, while each of its copies is replaced many times. The memory is in the balance: 200 copies make 100 new ones per hour, and 100 new ones per hour keep 200.

::: check chk:f5-07-half-ceiling
A change in the gene lowers the ceiling from 125 to 90 copies per hour, with the same $g$ and $K_\mathrm{half}$. Does the cell still have a memory? What becomes of cells that were on?
:::

::: check chk:f5-07-read-the-crossings
In @fig:f5-07-three-crossings, make the line of the loss steeper by turning it round zero. Say what happens to the crossing at 50 and to the one at 200.
:::
