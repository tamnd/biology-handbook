---
title: Three genes in a ring
---

In 2000 Michael Elowitz and Stanislas Leibler reported cells of the gut bacterium *Escherichia coli* that grew brighter and darker, over and over, for hours [@elowitz2000]. No light and no food told them when. The period was longer than the time in which such a cell divides, so the state of the rhythm went from mother to daughters.

They had put into the cells a small ring of three genes of their own choice. None of the three belongs to a natural clock. They come from the switch for milk sugar, from a gene of resistance, and from a virus of bacteria. The result of putting them together was called the repressilator.

## A ring of brakes

Each of the three genes makes a repressor. This is a protein that sits down beside a gene and stops its reading. The first stops the second, the second stops the third, and the third stops the first. Let your finger go round @fig:f5-08-gene-ring once.

Protein 1 is many, so gene 2 is stopped, and protein 2 becomes rare as it is diluted and broken down. Now nothing stops gene 3, and protein 3 fills the cell. It stops gene 1, and protein 1 becomes rare. So protein 1 has caused its own fall, by way of the two others. That is a brake on itself. And it is late, because each step waits until a protein has gathered or gone.

::: figure fig:f5-08-gene-ring {fig=f5-08-gene-ring width=1 alt="On the left three boxes, protein 1, protein 2 and protein 3, in a ring. A dashed arrow with a minus sign leads from each to the next. On the right three waves of the same form follow each other, with tops in the order 1, 3, 2, between about 0.5 and 13, over 20 lifetimes."}
Left: each repressor stops the next. Right: the three amounts, computed from @eq:f5-08-ring with $n = 3$ and $\alpha = 20$, in units of the amount that halves the making. Time runs in mean lifetimes of a repressor.
:::

Put two brakes in the ring in place of three. Then 1 stops 2, and 2 no longer stops 1. Protein 1 has helped itself. That ring is no clock but a switch with two states, and Chapter 7, Switches, tells its story. Count the brakes: an odd number round the ring gives a brake on itself, an even number a push for itself.

## The numbers of the ring

::: model mod:f5-08-ring (Three repressors in a ring) {lean="none: a set of assumptions about genes in a cell, written as equations"}
*Assumptions.* The three genes and proteins behave alike. Amounts are smooth numbers. The making of each protein follows a falling [[hill-function]] of the repressor before it, with the steepness $n$. Each protein is lost at the rate $g$ per molecule. The messenger is left out.

*The equations.*
$$ \frac{dp_1}{dt} = g \left( \frac{\alpha}{1 + p_3^{\,n}} - p_1 \right), \quad \frac{dp_2}{dt} = g \left( \frac{\alpha}{1 + p_1^{\,n}} - p_2 \right), \quad \frac{dp_3}{dt} = g \left( \frac{\alpha}{1 + p_2^{\,n}} - p_3 \right). $$ {#eq:f5-08-ring}

*Where it fails.* A cell has a small number of molecules of each kind, so chance matters, and the model has none.
:::

One unit of $p$ is the amount that halves the making of the next protein. The letter $\alpha$ (alpha) is the amount that a gene would keep up with no brake at all. There is no delay $\tau$ in these equations. The delay is made by the three steps.

Where is the balance? With all three alike, $p^* (1 + p^{*n}) = \alpha$. For $n = 3$ and $\alpha = 20$ try some values: $2 \times 9 = 18$ is too small, and $2.1 \times 10.26 = 21.5$ too large. A few more trials give $p^* = 2.06$.

::: derivation der:f5-08-ring (When the ring swings) {lean="none: only small gaps are followed, which is a step of modelling and not of proof"}
Follow small gaps $x_1$, $x_2$, $x_3$ from the balance. If protein 3 is above it by $x_3$, gene 1 makes less, by $s\, x_3$. Here $s$ is the steepness of the answer at rest. So
$$ \frac{dx_1}{dt} = -g \left( x_1 + s\, x_3 \right), $$
and the same for the two others round the ring. From the Hill curve one finds
$$ s = n\, \frac{p^{*n}}{1 + p^{*n}}. $$

By the likeness of the three, look for a swing in which the waves are a third of a turn apart. The figure shows the order: protein 3 has its top a third of a turn after protein 1. Take all three of size $A$, with $x_1 = A \cos \omega t$ and $x_3 = A \cos(\omega t - \frac{2\pi}{3})$.

Since $\cos \frac{2\pi}{3} = -\frac{1}{2}$ and $\sin \frac{2\pi}{3} = \frac{\sqrt{3}}{2}$, the push of protein 3 on protein 1 is
$$ -g s\, x_3 = g s A \left( \tfrac{1}{2} \cos \omega t - \tfrac{\sqrt{3}}{2} \sin \omega t \right). $$

The first part is in step with $x_1$ and feeds it at the rate $\frac{gs}{2}$. The loss takes $g$. So the size $A$ grows at the rate
$$ g \left( \frac{s}{2} - 1 \right). $$ {#eq:f5-08-ring-growth}
The second part turns the wave, with $\omega = \frac{\sqrt{3}}{2}\, g s$. The swing grows if $s > 2$.
:::

The result has a clear meaning. A drop of protein 1 must come back round the ring larger than it left. If the answer of a gene is too flat, each step weakens the swing, and it dies. Since $s$ is always below $n$, a Hill curve with $n = 2$ or less gives no rhythm in this model, however strongly the genes are read. A steep brake is needed, and so a repressor that acts in groups helps.

::: example ex:f5-08-ring-period (The numbers of one ring)
For $n = 3$ and $p^* = 2.06$, first $p^{*3} = 2.06 \times 2.06 \times 2.06 = 8.74$. Then
$$ s = \frac{3 \times 8.74}{9.74} = 2.69, $$
which is above 2, so the ring swings. At the border the steepness is 2, and $\omega = \sqrt{3}\, g$. The period there is $2\pi/(1.732\, g) = 3.63/g$, a little under four mean lifetimes. Full swings are slower: the computed period in @fig:f5-08-gene-ring is 6.5 lifetimes.
:::

The period is set by the lifetime of the proteins. If a protein is stable and is lost only as the cell grows and divides, one mean lifetime is 1.44 generations, and the computed period is 9.4 generations. That is the span of a working day for cells that divide every hour.

## What was seen in cells

::: evidence ev:f5-08-ring-cells (Is a ring of three brakes enough?)
*Question.* Can three genes that belong to no clock make a rhythm, and what makes it poor?

*Method.* A protein that glows under light was tied to one gene of the ring, and single cells were watched under the microscope. Laurent Potvin-Trottier and co-workers held cells in narrow channels and followed them for many generations [@potvintrottier2016].

*Control.* The same ring was compared with changed ones: with and without the fast break-down of the proteins, and with the glowing protein in another place.

*Result.* In the first work the period was 160 minutes, give or take 40 [@fernandeznino2017], and only about 40 percent of the cells were seen to swing [@vandervlist2025]. In the later one all cells swung. Without the fast break-down the period was about ten generations. In the best ring it was about 14 generations, and the single periods scattered by 14 percent.

*Rules out.* That a rhythm needs genes that were shaped to be a clock.

*Open.* The rings ran in one species in the laboratory. That natural clocks work in the same way does not follow.
:::

The best rings were so regular that a whole flask of cells, set once, went on in step without a signal between the cells. A colony on a plate grew rings of light and dark, like a tree [@potvintrottier2016]. The scatter that is left comes from chance in small numbers of molecules, and Chapter 12, Small numbers, takes that up.

The model says about nine generations and the cells without fast break-down say ten. Be careful with this. The value $\alpha = 20$ was chosen for the figure, and $\alpha = 100$ gives 14.7 generations. The model earns trust by its other statement: too flat an answer, no rhythm.

::: check chk:f5-08-count-the-brakes
A ring has five repressors, each of which stops the next. Does a protein in it act as a brake on itself or as a push? What about four?
:::

::: check chk:f5-08-longer-life
In a ring of the model the proteins are made to last twice as long, and $\alpha$ and $n$ stay the same. What happens to the period, and why?
:::
