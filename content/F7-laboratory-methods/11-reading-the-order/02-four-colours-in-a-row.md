---
title: Four colours in a row
---

A strip of paper comes out of a printer. On it are hills in four colours, one behind the other, like the teeth of a comb. Under each hill the computer has printed a letter. In 1986 the first machine of this kind was described [@smith1986].

The four lanes had one weakness. If one lane runs a little faster than the next, for example because the gel is warmer in the middle, the order gets mixed. The cure is to run all chains in *one* lane. But then you need another sign that tells at which letter each chain ended.

## A dye in place of a lane

The sign is a colour. Lloyd Smith, Leroy Hood and co-workers tied one of four dyes to the primer, a different dye for each of the four tubes [@smith1986]. After the copying they put the four tubes together and let the mixture run through one gel. A beam of light meets the gel near its lower end. As each group of chains passes, it shines in its own colour, and a computer writes down which one. The dyes work by [[fluorescence]] (Chapter 8, Light).

A year later James Prober and co-workers put the dye on the *stop letter* [@prober1987]. This is a small change with two gains.

- One tube is enough. All four stop letters can be in it together, since each brings its own colour.
- A chain that ends for another reason stays dark. When the enzyme falls off, there is no stop letter at the end, so there is no dye. The false band in all four lanes, which you met in @sec:chains-that-stop-early, is gone.

In both forms the chains come past the detector one after the other. The picture in space has become a picture in time, and @fig:f7-11-four-colours shows two pieces of it.

## Read the trace

::: figure fig:f7-11-four-colours {fig=f7-11-four-colours width=1 alt="Two curves of light against time, each made of four coloured lines. (a) Early: twenty narrow peaks stand apart, and below each stands its letter, A T G T C T T T A T C T T C A A A G T T. (b) Late: the peaks are wide and run into each other. The same letters stand below, but three of them are replaced by N."}
The light at the end of one lane, drawn by a program from the start of the gene for Pgk1 and a rule for the width of the hills. Full lines are A (green) and T (orange), the dashed line is C and the dotted line is G. (a) Early in the run. (b) The same letters as they would look late in a run.
:::

::: example ex:f7-11-read-the-trace (Three letters in one hill)
Find the letters 6, 7 and 8 in @fig:f7-11-four-colours. In (a) there are three orange hills with two dips between them, so three times T.

In (b) the three have grown into one wide hill. Its width still tells that it holds about three letters. But where does the second T begin? The program is not sure, and it writes N for one of them. The same happens to the row of three A.

So the *first* place where a late trace fails is a row of the same letter. You will meet this again in a machine that works in another way.
:::

Why do hills get wide and run together? Each group of chains spreads by chance while it runs, as each thing does that wanders in water. And the step from one length to the next gets smaller in proportion.

::: example ex:f7-11-one-letter-more (One letter more)
A chain of 51 letters is longer than one of 50 by the part $1/50 = 0.02$, or 2 percent. A chain of 801 letters is longer than one of 800 by $1/800 = 0.00125$, which is 16 times less. The gel has to tell apart two things that are nearly equal.
:::

So the reading ends somewhere, and in practice it ended after 400 to 800 letters [@bentley2008]. There is no wall at that place. The doubt grows from letter to letter.

## Two colours in one place

What does it mean when two hills stand at the *same* place, both half as high as their neighbours? The tube held two kinds of DNA that differ in one letter. This can be a fault: a second DNA got into the tube. It can also be the truth. Many wild yeasts have two copies of each chromosome, one from each parent cell. If the copies differ in one letter, half of the chains end with one colour and half with the other. The trace cannot tell them apart. What helps is a blank with no template and a second portion from the same yeast, taken on its own from the start (Chapter 2, Controls).

*What is measured?* The colour and the strength of light at one place, against time. *What is assumed?* That hills come in the order of length, and that each hill is one letter. *How does it fail?* Late hills merge, first of all in rows of one letter. *What does a reader ask to see?* The trace, together with the letters.

This way of reading is still in use where one short stretch is asked for. An example is the check of a joined piece of DNA (Chapter 10, Joining).

::: check chk:f7-11-double-from-here
A trace has single hills up to letter 60. From letter 61 on, two hills stand at nearly each place, up to the end. The yeast has two copies of the gene. What kind of difference between the copies makes all later letters double? (Think of the lengths.)
:::

::: check chk:f7-11-dark-chain
Dye on the primer, or dye on the stop letter: in which of the two do you see a chain that ended because the enzyme fell off? Say why.
:::
