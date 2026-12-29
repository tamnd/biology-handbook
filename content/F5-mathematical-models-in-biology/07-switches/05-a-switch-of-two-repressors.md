---
title: A switch of two repressors
---

You understand a clock better when you have built one. In 2000 Timothy Gardner, Charles Cantor and James Collins built a switch that no bacterium had before [@gardner2000]. They did not copy the genes of the milk sugar. They took the rule, a positive loop with a bend, and made the smallest thing that follows it: two repressors, each of which blocks the gene of the other. They called it a toggle switch, after the lever that flips from side to side.

Picture two neighbours who each play music and turn theirs down when the other is loud. Both at the same middle strength does not last. One gets a little louder, the other turns down, the first turns up. In the end one plays and one is silent.

## Count the minuses

Protein 1, with $x$ copies, blocks the making of protein 2. Protein 2, with $y$ copies, blocks the making of protein 1. Two minuses, so the loop is positive. Each of the two repressors also works in pairs or larger groups, which gives the bend.

::: model mod:f5-07-toggle (Two repressors that block each other) {lean="none: the assumptions are about living cells; the mathematics is in the derivation below"}
*Assumptions.* The two proteins are alike in their numbers: the same ceiling $k$, the same loss $g$ and the same half point $K_\mathrm{half}$. Each blocks in pairs. The reading of the gene is left out as a step of its own.

*Equations.*
$$ \frac{dx}{dt} = \frac{k}{1 + (y/K_\mathrm{half})^2} - g\,x, \qquad \frac{dy}{dt} = \frac{k}{1 + (x/K_\mathrm{half})^2} - g\,y. $$ {#eq:f5-07-toggle}
In words: *each protein is made at full speed when the other is absent, at half speed when the other is at its half point, and it is lost like any other.*

*Where it fails.* Two real proteins differ in their numbers. Gardner and co-workers let the ceilings and the exponents differ.
:::

A test at the edges. With $y = 0$ the first equation is $dx/dt = k - g\,x$, the protein of Chapter 3 that nothing blocks. With $y$ far above the half point almost nothing is made, and $x$ fades.

## Two numbers, one plane

Two proteins need two axes. Chapter 5, Phase lines and planes, draws such a system as a [[phase-plane]]: each point is one pair of numbers, and the state of the cell walks about in the plane. A line on which one of the two numbers stands still is a [[nullcline]]. For $x$ this line is $x = (k/g)/(1 + (y/K_\mathrm{half})^2)$. With $k = 125$ per hour, $g = 0.5$ per hour and a half point of 100, fill in the last two rows.

| Copies $y$ | $1 + (y/100)^2$ | $x$ that stands still |
| --- | --- | --- |
| 0 | 1 | 250 |
| 50 | 1.25 | 200 |
| 100 | 2 | 125 |
| 200 | 5 | |
| 300 | 10 | |

The line for $y$ is the same with the axes exchanged. Where the two lines cross, both numbers stand still. @fig:f5-07-toggle shows three crossings.

::: figure fig:f5-07-toggle {fig=f5-07-toggle width=0.72 alt="A square graph, copies of protein 1 across and of protein 2 upwards. A solid and a dashed falling curve cross at filled circles at 50 and 200 and at 200 and 50, and at an open circle on the diagonal at 111 and 111. The diagonal is dotted. Paths with arrows below it end at 200 and 50, and paths above it end at 50 and 200."}
The plane of the toggle switch with made-up numbers. On the solid line $x$ stands still, and on the dashed line $y$ does. The arrows show the way of the cell in time. The dotted diagonal is the border between the two states.
:::

::: derivation der:f5-07-toggle (The three crossings) {lean="none: a factorisation of two equations, written out in full"}
*Step 1. Measure in half points.* Put $x = u\,K_\mathrm{half}$ and $y = v\,K_\mathrm{half}$, and use $q = k/(g\,K_\mathrm{half})$ again. At rest
$$ u\,(1 + v^2) = q, \qquad v\,(1 + u^2) = q. $$

*Step 2. Subtract the second from the first.* The left sides differ by $u + u\,v^2 - v - v\,u^2$. Sort this: $(u - v) - u\,v\,(u - v)$. So
$$ (u - v)(1 - u\,v) = 0. $$
A product is zero when one of its factors is zero. That gives two cases.

*Step 3. The case $u\,v = 1$.* The first equation is $u + (u\,v)\,v = q$, so $u + v = q$. With $v = 1/u$ and one multiplication by $u$ this is $u^2 - q\,u + 1 = 0$. It is @eq:f5-07-quadratic again. For $q = 2.5$ the pair is 2 and 0.5, or 200 and 50 copies.

*Step 4. The case $u = v$.* Then $u + u^3 = q$. The left side rises from zero without end, so there is one root. For $q = 2.5$ it is $u = 1.115$. Both proteins have 111 copies.
:::

The two-protein switch and the one-protein switch obey the same condition, $q > 2$. This agreement comes from the exponent 2 and the equal numbers. The reason holds more widely: two stable states need a loop that is strong enough at its half point.

The middle state is not stable. From (120, 110) the cell goes to (200, 50), and from (110, 120) to (50, 200). By the symmetry of the two equations the diagonal is the border: a cell with more of protein 1 ends with protein 1.

## Flip it

To flip the switch, take away the winner for a while.

::: example ex:f5-07-flip (A chain of causes, from one state to the other)
A cell rests at 200 copies of protein 1 and 50 of protein 2. A signal now makes protein 1 useless as a repressor.

1. Nothing blocks the gene of protein 2 any more. It is made at the full 125 copies per hour, and its number goes up.
2. Protein 2 blocks the gene of protein 1. The making of protein 1 falls, and its number goes down.
3. If the signal stops after 1 hour, the numbers are 174 and 129. Protein 1 still leads. The cell goes back to its old state.
4. If the signal stops after 2 hours, they are 134 and 177. Protein 2 leads now. It keeps protein 1 low, and the cell goes on by itself to 50 and 200.

The signal is gone, and the cell is on the other side. (The numbers in steps 3 and 4 come from a short computer program of the author.)
:::

::: evidence ev:f5-07-toggle (Does a built switch remember?)
*Question.* Do two genes that repress each other hold either state after the signal has gone?

*Method.* The authors joined the two genes on a ring of DNA in *Escherichia coli*. A green light showed which side was on. A chemical signal was given for 6 hours and then washed out, and the light was followed [@gardner2000].

*Control.* Other bacteria got a ring in which one of the two repressors was missing, so that no loop was closed.

*Result.* With the closed loop the bacteria stayed on after the signal was gone, and the controls went back within 5 hours. A second kind of signal turned the switch off, and it stayed off. In one version both states were followed for 22 hours without a signal and did not change.

*Rules out.* A state that lasts only because the light or the signal fades slowly. The control had the same light and the same signal.

*Open.* Of six versions, five had two states and one had not. In that one the two sides were too unequal. So the plan of two minuses is not enough, and the numbers decide.
:::

The failure teaches too. Think of the two lines of @fig:f5-07-toggle. Make the ceiling of protein 2 larger and larger. Its line moves away from the other, two of the three crossings meet and vanish, and one state is left. An exercise lets you find this with a pencil.

::: check chk:f5-07-toggle-table
Fill in the last two rows of the table of the line. Which of the five points of the table are states of rest?
:::

::: check chk:f5-07-toggle-start
A cell of @fig:f5-07-toggle starts with 20 copies of protein 1 and 90 of protein 2. Where does it end? Where does a cell end that starts with exactly 90 of each, and would you expect to see this in a flask?
:::
