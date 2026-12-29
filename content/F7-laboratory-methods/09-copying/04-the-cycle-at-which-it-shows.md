---
title: The cycle at which it shows
---

In 1993 Russell Higuchi and co-workers pointed a video camera at a row of closed tubes in a copying machine [@higuchi1993]. In the tubes was a dye that glows more when it sits in double-stranded DNA. Round after round the tubes stayed dark. Then one began to glow, and some rounds later the next. The tubes with the most DNA at the start came first.

Until then people had looked at the end. They ran the copies on a gel after 30 or 40 rounds and compared the bands. But at the end many tubes have reached the plateau, and there rich and poor starts look alike. The camera looked at the way, and the way remembers the start.

## Watch the light

::: definition def:f7-09-qpcr (Quantitative PCR) {lean="none: the name of a method"}
**Quantitative PCR** is a polymerase chain reaction in which the amount of DNA is followed by light after each cycle, so that the number of molecules at the start can be found.
:::

*What is measured?* The light of a tube after each round. A dye or a glowing probe makes it, and Chapter 8, Light, tells how such light arises.

For many rounds the light is lost in the glow of the tube itself. Then it climbs out. Draw a level line across all curves, low, in the part where they still climb freely. This line is the *threshold*. Each curve crosses it at some place, often between two whole rounds.

::: definition def:f7-09-quantification-cycle (Quantification cycle) {lean="none: a rule of measurement"}
The **quantification cycle** of a tube is the number of cycles at which its light reaches the threshold. Its sign is $C_q$. It need not be a whole number.
:::

A *small* $C_q$ means *much* DNA at the start. Say it to yourself twice, for this is where people slip.

## A dilution series

Take a solution and thin it to a tenth, and this one again to a tenth, and so on. This is a chain of [[dilution|dilutions]]. How far apart will the curves lie?

::: example ex:f7-09-tenfold-steps (How many cycles is a factor of ten?)
At the threshold all tubes hold the same number of molecules. The thinner tube has to make up for a factor of ten. It does so in $k$ cycles with $(1+p)^k = 10$. Take the logarithm of both sides: $k \ln(1+p) = \ln 10$. With $p = 1$ this gives
$$ k = \frac{\ln 10}{\ln 2} = 3.32. $$
With $p = 0.9$ it takes longer:
$$ k = \frac{\ln 10}{\ln 1.9} = 3.59. $$
:::

@fig:f7-09-dilution-series (a) shows such a series, drawn by a program that copies with $p = 1$ and adds a little noise and a plateau. The five curves have the same shape and stand 3.32 cycles apart. At the end they come together.

::: figure fig:f7-09-dilution-series {fig=f7-09-dilution-series width=1 alt="Panel a: light against cycle from 0 to 40 for five tubes with a million, 100,000, 10,000, 1,000 and 100 molecules. Five S-shaped curves of the same shape follow each other at equal distances and end at nearly the same height. A dashed threshold crosses them low down at 14.9, 18.3, 21.6, 24.9 and 28.2. Panel b: quantification cycle against the number of molecules on a tenfold scale. Five points lie on a falling line with slope minus 3.32, and a second, dashed line for p equal to 0.9 falls faster, with slope minus 3.59."}
Simulated data. (a) Five tubes, each with a tenth of the DNA of the one before. The dashed line is the threshold. (b) Where each curve crosses it, against the number of molecules at the start. The dashed line shows the same series with $p = 0.9$.
:::

Panel (b) is a [[calibration-line|calibration line]] as in Chapter 1 of this volume. An unknown tube is read back from it, from the cycle to the number of molecules, and only between the first and the last known sample.

The slope has a second gift: it tells $p$. A steeper fall means more cycles for each factor of ten, and so a smaller $p$. From $(1+p)^k = 10$ follows $p = 10^{1/k} - 1$, where $k$ is the slope without its minus sign.

::: example ex:f7-09-slope-to-p (Read p from the slope)
Two dilution series (made-up numbers) give lines with the slopes $-3.45$ and $-3.10$. The first gives $p = 10^{1/3.45} - 1 = 0.95$, and the second gives $p = 10^{1/3.10} - 1 = 1.10$.

A molecule cannot be copied more than once in a round. So a $p$ of 1.10 is no better copying. It is a sign that something is wrong with the series, for example a wrong dilution, or a substance in the strong samples that slows the enzyme down.
:::

## Protein X once more: how much message?

The poster of Chapter 1 said that Hsp104 rises to three times its amount when yeast goes from 25 °C to 37 °C. Does the cell also make more of the message, the RNA that is copied from the gene *HSP104*? This copying of a gene into RNA is [[transcription>]].

DNA polymerase needs a DNA template. So first another enzyme writes the RNA back into DNA. After that, the tubes are filled as before. Three cultures were grown at each temperature. To find out whether each tube got the same amount of RNA, a second message was measured too, one that does not change with warmth.

| | 25 °C, cultures 1, 2, 3 | Mean | 37 °C, cultures 1, 2, 3 | Mean |
| --- | --- | --- | --- | --- |
| $C_q$ of the message of X | 24.0, 24.2, 23.8 | 24.0 | 20.6, 20.9, 20.6 | 20.7 |
| $C_q$ of a message that stays | 19.0, 19.1, 18.9 | 19.0 | 19.0, 19.2, 18.8 | 19.0 |

::: example ex:f7-09-message-of-x (From cycles to a ratio)
*Example with made-up numbers.* The message that stays has the same mean at both temperatures, 19.0. So the tubes got equal amounts of RNA, and nothing has to be corrected.

The message of X shows $24.0 - 20.7 = 3.3$ cycles earlier in warm cells. With $p = 1$ each cycle is a factor of 2, so there was $2^{3.3} = 9.8$ times as much of it: about ten times.

With $p = 0.9$ each cycle is a factor of 1.9, and the same tubes would say $1.9^{3.3} = 8.3$.
:::

So the message rises to about ten times, and the protein to three. Is one of the two methods wrong? No. A protein can stay in the cell long after its message has gone, and a message can wait for its turn at the ribosome. A paper that measures the message has not measured the protein.

Note what the example has assumed without a word: the same $p$ for both temperatures and for each round up to the threshold, and a second message that stays.

## How it fails, and what to ask

*The copying of the two stretches differs.* Two different genes have each their own $p$, and you saw in @sec:thirty-doublings what a small difference does.

*The dye does not care.* A dye that sits in double-stranded DNA glows for any DNA, also for a wrong stretch or for primers that have copied each other. At the end the machine can warm the tubes slowly and watch at which temperature the strands part. Two kinds of product part at two temperatures.

*DNA was in the RNA.* The gene itself is in each cell. If some of it stays in the sample, it is copied like the message. The control is a tube in which the enzyme that writes RNA into DNA was left out. It must stay dark for many cycles more.

*Something in the sample slows the enzyme.* Plants and soil are full of such substances. The tubes show late and look poor. A known amount of foreign DNA, added to each sample, would show late too.

There is a list of what a paper should tell, so that others can judge it [@bustin2009]. For a reader, five questions do most of the work. What was $p$, and how was it found? How many *cultures*, not tubes? Which message was used as the one that stays, and who showed that it stays? Did the tube with water stay dark? And was the difference larger than the one between two cultures of the same kind?

::: check chk:f7-09-read-cq
Two samples of yeast give $C_q = 26.1$ and $C_q = 22.1$ for one message, and 18.0 and 19.0 for a message that stays. Let $p = 1$. (a) Which sample has more of the first message, by the bare numbers, and how many times? (b) The two tubes did not get the same amount of RNA. Which got more, and by which factor? (c) What ratio is left after the correction?
:::
