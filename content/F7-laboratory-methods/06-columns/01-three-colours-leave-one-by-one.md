---
title: Three colours leave one by one
---

Two friends walk down the same street at the same speed. One looks into every second shop, and the other into every tenth. After an hour they are far apart, and neither of them walked faster.

This is the whole idea of a column. You met it in Volume F3 as [[chromatography]]: a mixture is carried by a liquid that moves past something that does not. The botanist Mikhail Tsvet, also written Tswett, gave the method its name in 1906, when he parted the colours of leaves [@tsvet1906]. Two questions were left open there. Why does a band get broad? And how many stops are enough?

## What the machine sees

Most proteins have no colour. So a detector stands at the end of the column, a small window with a lamp on one side. Many proteins take away a little ultraviolet light, because of the rings in some of their side chains (Chapter 8, Light). The detector draws one line: how much light is missing, against the volume that has run out.

This line is the *chromatogram*. A protein that comes out makes a hill in it, a *peak*. The volume at the top of the peak is the *elution volume* of that protein. "To elute" means to wash off. The liquid is called the buffer, because it keeps the pH steady.

The line shows light that is missing, and no more. It does not say which molecule took the light, or whether one kind of molecule or five made the hill. A name beside a peak is a claim. It needs its own evidence, such as a gel of the glasses under the peak or a test of activity.

::: check chk:f7-06-what-a-peak-says
A chromatogram has one tall peak, and the authors write "protein A" above it. Which two things has the detector not told you?
:::

## A race with many small stops

Now build the simplest race that still behaves like a column. Time goes in steps. In each step a molecule is in the liquid and is carried one place forward, or it sits on a bead and rests. Then chance decides again, with no memory of the step before.

Let molecule A be in the liquid in half of the steps, and molecule B in four steps of ten. Each molecule goes its own way, by chance. But a crowd of them has a rule, the rule of a coin that you know from Volume F4.

After $n$ steps, a kind of molecule that moves with the chance $p$ has gone $np$ places on average. The spread around this middle has a [[standard-deviation]] of $\sqrt{np(1-p)}$.

::: example ex:f7-06-small-stops (Two crowds after 100 and after 400 steps, with made-up chances)
*After 100 steps.* A has gone $100 \times 0.5 = 50$ places on average, and B $100 \times 0.4 = 40$. The gap is 10 places. The spreads are $\sqrt{100 \times 0.5 \times 0.5} = 5$ and $\sqrt{100 \times 0.4 \times 0.6} = 4.9$ places. The two crowds still overlap.

*After 400 steps.* Now A stands at 200 and B at 160. The gap is 40 places, four times as large. The spreads are $\sqrt{400 \times 0.5 \times 0.5} = 10$ and $\sqrt{400 \times 0.4 \times 0.6} = 9.8$ places. They have only doubled.

*What to keep.* In a race four times as long the gap grew four times, and the width two times. So the crowds came apart, although each of them got broader.
:::

@fig:f7-06-small-stops shows the two crowds. In the lowest row each kind is spread over many places, and yet almost no A stands among the B.

::: figure fig:f7-06-small-stops {fig=f7-06-small-stops width=1 alt="Three rows show how far two kinds of molecule have come after 25, 100 and 400 steps. After 25 steps the two hills of balls lie on each other. After 100 steps they overlap in part, with their middles at 50 and 40 places. After 400 steps the middles stand at 200 and 160, and the hills hardly touch."}
The race with small stops. Filled blue balls move in 5 of 10 steps, open red brown ones in 4 of 10. The curves are the exact chances, drawn to one height. The 40 balls of each kind are placed by lot, and only their place from left to right has a meaning.
:::

This is why a column has millions of small beads. One stop decides nothing: a molecule of A may stay longer than a molecule of B. After hundreds of stops the lucky and the unlucky moments even out, and the small difference between the two kinds remains.

So a band gets broad by chance, and more steps make it broader. Bands also spread for other reasons, for example because some paths between the beads are shorter than others.

## Two men and a wet powder

In June 1941 two chemists from a laboratory for wool in Leeds spoke at a meeting in London. Archer Martin was 31 years old and Richard Synge 26. The makers of wool paid for the work. Which amino acids does wool hold, and how much of each [@ettre2001]?

Some amino acids are so alike that no older method parted them well. But one of two such substances may dissolve a little better in water than in chloroform. So the pair had built a machine that moved water and chloroform past each other in many tubes. It gave 39 steps of exchange. They watched it day and night in shifts of four hours, and the vapour made them drowsy. Martin later called it a fiendish piece of apparatus [@ettre2001].

Then came the thought that replaced the machine. The two liquids need not both move. Hold one of them still, and let the other flow past it. They took silica gel, a powder that dries the air in the case of a balance, and let it soak up water. They packed this into a glass tube and let the chloroform run through. A dye in the water turned red where an acid was, and so showed the bands.

The paper came out in the same year, and it had a theory too [@martinsynge1941]. Engineers count how many ideal steps a tower for distilling is worth, and call each of them a plate. Martin counted his glass tube in the same way. The two shared the Nobel Prize in Chemistry in 1952 [@ettre2001].

::: definition def:f7-06-theoretical-plate (Theoretical plate) {lean="none: a term of laboratory work"}
A **theoretical plate** is a piece of a column in which a substance shares itself once between the liquid that moves and the part that stays. The number of plates is a count of how sharp the peaks are: $N = (V/\sigma)^2$, where $V$ is the elution volume of a peak and $\sigma$ its standard deviation in volume. With the width $w$ at the base of the peak, which is about $4\sigma$, the same number is $N = 16 (V/w)^2$.
:::

No plate can be found in the tube. The number says that the column does as well as a stack of $N$ ideal steps. A peak at 10.0 mL with a base width of 0.8 mL has $N = 16 \times (10.0/0.8)^2 = 2500$ plates. The count is fair only when the liquid stays the same for the whole run.

::: check chk:f7-06-race-longer
A race of 100 steps has a gap of 10 places and a spread of 5 places. What are the gap and the spread after 900 steps?
:::

## What to ask of any column

*What is measured?* Missing light, against volume. *What must be assumed?* That no molecule broke or clumped on the way, and that a second run would give the same picture. *How does it fail?* Two kinds leave together, or a protein stays on the beads for good and is never seen. *What should a reader ask to see?* The whole chromatogram from the first drop to the last, and a gel or a test for the glasses that were used. A figure that starts at 9 mL may hide a large peak at 8 mL, where clumps come out.
