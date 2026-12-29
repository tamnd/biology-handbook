---
title: Pieces sorted by length
---

In 1971 Kathleen Danna and Daniel Nathans in Baltimore had a tube of clear fluid. In it was the DNA of a monkey virus called SV40, a small ring, and the enzyme of Hamilton Smith had cut it. The tube looked like water. They put a drop on a gel, let a current run through it, and found eleven bands. The enzyme had made eleven different pieces of each ring, always the same eleven [@dannanathans1971].

The longest had about 1,000 base pairs and the shortest about 110. (The paper gives masses. We divided by 650, the mean mass of a base pair.) So a molecule that nobody could see gave a pattern that everybody could read.

## Why a gel sorts

DNA carries a negative charge at each phosphate. In an electric field it moves to the plus side. You might think that a long piece runs faster, since it has more charge. But it also has more drag in the water, and by the same factor. In plain water long and short pieces move at nearly the same speed.

A gel changes this. It is a net of threads with water in its holes. A short piece slips through. A long piece must thread its way like a snake through a hedge, and it is held back at each turn. So after an hour the short pieces lie far from the start and the long ones near to it. This is [[gel-electrophoresis>|gel electrophoresis]], and Volume F7 has the method.

You can see such sorting at home, with dyes in place of DNA. The dyes for food are small molecules with a negative charge. They differ in size, shape and charge, so they part.

:::: lab lab:g2-13-dyes-in-agar (Colours that part in a gel) {kind=home kit=extras number=37 adult=true hazard=2 minutes=120 replicates=5 control="the same gel with the same dyes and no battery" people=none}
*Question.* Is a green food colour one dye or two? Do its dyes keep the same distance ratio in each lane?

*Your prediction.* Write down which side the colours will move to, and whether red, blue and yellow will come out at the same place.

*You need* a flat plastic box, agar powder from a food shop, baking soda, and food colours in blue, red, yellow and green. You also need three batteries of 9 V with clips and wire, two pencil leads, a comb cut from a plastic card with five teeth, a dropper and a spoon of glycerine from a drugstore.

1. Stir 2 g of baking soda into one litre of water. This is the running fluid. Do not use table salt.
2. An adult heats 0.5 g of agar in 50 mL of this fluid in a microwave oven until it is clear, lets it cool a little, and pours it into the box. Hang the comb in it near one end. Wait until the gel is firm, and pull the comb out. Five small wells are left.
3. Cut away a strip of gel at both ends, and lay a pencil lead into each gap. Fill in running fluid until it covers the gel by a few millimetres.
4. Mix one drop of each colour with a drop of glycerine, so that it sinks. Fill green into three wells, and blue and yellow into the two others.
5. Join the batteries in a row, plus to minus. Three of them give 27 V, and you take no more than three. Join the *minus* end to the lead near the wells and the plus end to the other lead. Small bubbles at the leads show that a current runs.
6. After 30 to 45 minutes take a battery off first. Measure the way of each colour from the edge of its well, in millimetres.
7. The control is a second gel with the same colours and no battery, for the same time.

*Look at the result.* Which colour went furthest? Divide the way of the slow dye by the way of the fast dye in each of the three green lanes. How far apart are the three values? The spots of the control grow in all directions and go nowhere: this is diffusion, and it also blurs the spots in the current.

*Go on.* Do the run on five days, and put all ratios in one table.

::: safety
An adult is there the whole time, does the heating, and joins the batteries last. Hot agar burns: do not touch it before it is firm. Never use more than three batteries and never a power supply from the wall. Take a battery off before you put a finger in the box. Table salt in the fluid would make chlorine, a poisonous gas, at the plus lead, so use baking soda only. The bubbles are a little hydrogen and oxygen: open a window and keep flames away. Glycerine and colours stain and make floors slippery. Eat nothing from this lab, and do not use the box for food again. The gel goes into the household waste, the fluid into the sink with much water, and the batteries to a collecting point.
:::
::::

The recipe follows a snack of the Exploratorium in San Francisco, which uses five batteries for 15 to 20 minutes [@exploratoriumgel]. We take three, so the dyes need more time. A school class has even sorted DNA in a gel box from household things [@ens2012]. We have not tried this lab with our own kit.

## A ruler for lengths

A band has a place in the gel, but no number on it. So one lane gets pieces of known length, the *ruler* (@fig:g2-13-gel-and-ruler, panel b). The usual one is the DNA of lambda, cut by HindIII. In our sequence this gives seven pieces, and the six longest are easy to see: 23,130, 9,416, 6,682, 4,361, 2,322 and 2,027 base pairs.

::: figure fig:g2-13-gel-and-ruler {fig=g2-13-gel-and-ruler width=1 alt="Panel a: a shallow box seen from the side, filled with a weak solution of baking soda. A block of gel lies in it with three spots of dye that have moved from a well towards the plus side, orange first, then red, then blue. Three small batteries in a row are joined to a rod at each end. Panel b: a gel with one lane of six bands, a second lane with one band, and beside it a curve on which longer pieces lie nearer to the wells, with one point for each of the six bands. A dashed line goes from the single band to the curve and down to a question mark between 2,000 and 10,000."}
Two gels. (a) The home lab from the side. Orange stands for a yellow dye, and the order of the colours is only an example. (b) A ruler of known pieces and one unknown piece. The distances in (b) are not measured: they follow a simple rule in which the length grows as the distance shrinks.
:::

Look at the ruler. Equal steps down the gel are not equal steps in length: the long pieces crowd together near the wells. Edwin Southern compared several rules for reading such a gel. In the best one, the length $L$ goes with *one divided by* the distance $d$ [@southern1979]. Between two bands of the ruler you may then read $L$ against $1/d$ as a straight line.

::: example ex:g2-13-read-the-ruler (An unknown piece)
Two bands of the ruler lie at \qty{25.2}{mm} (4,361 base pairs) and \qty{37.0}{mm} (2,322 base pairs). An unknown piece lies at \qty{30.0}{mm}. (Made-up distances.) How long is it?

One divided by the distance is 0.0397, 0.0270 and 0.0333, all in $\unit{mm^{-1}}$. The unknown lies $(0.0333 - 0.0270)/(0.0397 - 0.0270) = 0.50$ of the way from the short band to the long one. So $L = 2322 + 0.50 \times (4361 - 2322)$, which is about 3,300 base pairs.

A mean of the two distances would mislead you. The middle in *distance* is at \qty{31.1}{mm}, and there the piece is shorter.
:::

A length from a gel is good to a few parts in a hundred. That is enough for the puzzle that comes now.

## A map from lengths

The lengths of all pieces add up to the length of the whole DNA. A ring that is cut at $n$ places gives $n$ pieces. A line that is cut at $n$ places gives $n + 1$ pieces.

This holds for a pure DNA that is cut fully. Two pieces of the same length lie in one band, so the sum comes out too small. Tiny pieces run off the end of the gel. And when some sites stay uncut, you see extra long bands, and the sum comes out too large.

Here is a small ring of DNA. You met its name nowhere yet: it is called pBR322. Three enzymes, PstI, BamHI and PvuII, each cut it once. You cut it with one enzyme, with each pair, and with all three. @fig:g2-13-map-puzzle shows the gel. Cover the two rings on the right with your hand, and draw your own.

::: figure fig:g2-13-map-puzzle {fig=g2-13-map-puzzle width=1 alt="Left, a gel with seven lanes. Lanes P, B and V have one band each, 4,361. Lane P+B has 3,236 and 1,125. Lane P+V has 2,816 and 1,545. Lane B+V has 2,670 and 1,691. Lane P+B+V has 1,691, 1,545 and 1,125. Right, two rings with three marks each. On ring 1, B and V lie on opposite sides of P. On ring 2, B and V lie on the same side of P."}
A map puzzle. P is PstI, B is BamHI and V is PvuII. The numbers are base pairs. Which ring fits the gel? The bands are drawn from the known sequence, and this is no photograph.
:::

::: example ex:g2-13-the-puzzle (Where are the three cuts?)
*Step 1.* Each enzyme gives one band of 4,361. One cut opens the ring to one line, so the ring has 4,361 base pairs.

*Step 2.* P and B give $3236 + 1125 = 4361$. So B lies 1,125 from P on one side. Draw P at the top and B 1,125 along with the clock.

*Step 3.* P and V give $2816 + 1545 = 4361$. V lies 1,545 from P. But on which side? If it lies on the other side from B, you have ring 1. If it lies on the same side, you have ring 2.

*Step 4.* Let each ring predict the lane B+V. On ring 1 the way from B to V over P is $1125 + 1545 = 2670$, and the rest is 1,691. On ring 2 the two lie $1545 - 1125 = 420$ apart, and the rest is 3,941.

*Step 5.* The gel shows 2,670 and 1,691. It is ring 1. The last lane is a test: ring 1 predicts 1,691, 1,545 and 1,125, and there they are.
:::

One thing the gel cannot tell. Hold ring 1 before a mirror: all lengths stay the same. The lengths give the order of the cuts and the distances, up to a mirror image. To tell the two apart you need something with a direction, such as a gene that you know.

This is a map of real places on a real molecule. In Volume G1 you made a [[genetic-map]] from the share of recombinants, in units of chance. Here the unit is the base pair. In 1973 Danna, George Sack and Nathans had put the eleven pieces of SV40 in order in this way. Then they found on the map where the copying of the virus begins [@danna1973].

::: check chk:g2-13-third-lane
A friend cuts the same ring with P and B and sees three bands: 4,361, 3,236 and 1,125. The sum is twice too large. What has happened?
:::
