---
title: Four stops for electrons
---

At a railway station you can find the order of the stops without a map. Block the line somewhere, and look where the trains pile up. In front of the block all platforms are full. Behind it they are empty.

The chain of carriers can be read in the same way. A carrier with electrons is full, one without them is empty, and light can tell the two apart.

## Put five carriers in order

You have mitochondria with plenty of fuel and oxygen. Three poisons are known that each cut the chain at one place. After each cut you look at five carriers. @fig:m2-07-order-puzzle shows what you see.

::: figure fig:m2-07-order-puzzle {fig=m2-07-order-puzzle width=1 alt="A table with five carriers in the order of the alphabet: cytochrome a, cytochrome b, cytochrome c, NADH, ubiquinone. Three rows for three cuts. Cut 1: NADH is full, the other four are empty. Cut 2: cytochrome b, NADH and ubiquinone are full, cytochromes a and c are empty. Cut 3: all five are full. Below, five empty places in a row, joined by arrows, wait for the answer."}
Full marks hold electrons, and empty marks do not. The carriers stand in the order of the alphabet. The pattern is drawn as the chain predicts it. Copy the five empty places and fill them in.
:::

::: check chk:m2-07-solve-the-order
Take a pencil before you read on.

1. Which carrier comes first, before all three cuts?
2. Which two carriers lie between cut 1 and cut 2?
3. Which two lie after cut 2? Where does cut 3 lie?
4. The cuts leave two pairs whose order you do not know. The [[biochemical-standard-potential|potentials]] at pH 7 are, in volts: ubiquinone +0.045, cytochrome *b* +0.077, cytochrome *c* +0.254, cytochrome *a* +0.29 [@nelson2021]. Which order do you choose for each pair, and how sure are you?
:::

Did you get NADH, ubiquinone, *b*, *c*, *a*? The cuts give blocks, but not the order inside a block. The potentials give a shaky order. Ubiquinone and *b* differ by only 0.03 volts, and in plant mitochondria the two came out almost equal [@urban1969]. In a cell the ratio of full to empty shifts each value (Chapter 3, Carriers of electrons). So a third kind of evidence was needed.

## Who empties first?

In the 1950s Britton Chance and co-workers in Philadelphia followed the bands of single cytochromes with a light meter, through one second and less [@chance1956]. They also worked out the rule of the puzzle above, and called the place between full and empty the crossover point [@chance1958].

Now you can ask something new. Let a chain without oxygen fill up. Then add oxygen in one quick shot. The carrier next to oxygen must empty first, then the one before it, and so on back along the line.

::: evidence ev:m2-07-who-empties-first (Which band fades first?)
*Question.* In which order do the cytochromes give their electrons away when oxygen arrives?

*Method.* Bayard Storey took mitochondria of mung bean seedlings. They got succinate and no oxygen, until all cytochromes were full. Then oxygen was mixed in, and light of chosen wavelengths showed each cytochrome [@storey1969].

*Control.* All were followed in the same mitochondria with the same fuel.

*Result.* Half of the two *c* cytochromes was empty after about 2 and 3 milliseconds. The *b* cytochromes needed longer: about 8 milliseconds for one and 15 to 35 for another. A third one took half a second.

*Rules out.* A chain in which *b* stands nearer to oxygen than *c*.

*Open.* The slow *b* cytochrome needed half a second, far too long for a stop on the main line. Where does it stand?
:::

So three kinds of evidence agree: potentials, cuts and times.

## Along the line, with one pair of electrons

Follow two electrons now, in @fig:m2-07-electron-strip.

::: mechanism mech:m2-07-one-pair (From NADH to water)
1. NADH reaches the arm of complex I in the matrix. It gives two electrons at once, as a hydride, to a [[flavin]] called FMN. From there they go one behind the other along a row of small clusters of iron and sulfur, down to the membrane. The row is 7.3 nanometres long, from the flavin to the last cluster [@guo2017].
2. At its end a ubiquinone takes both electrons and two protons, and becomes ubiquinol. It moves off in the oil of the membrane until it meets complex III.
3. Complex III takes the pair apart [@sarewicz2021]. It hands the electrons on one at a time, for cytochrome *c* has one haem and can carry only one. So two cytochromes *c* leave, one after the other.
4. Complex IV collects four electrons from four cytochromes *c*. With them it turns one O₂ and four protons into two molecules of water.

::: figure fig:m2-07-electron-strip {fig=m2-07-electron-strip width=1 alt="Four panels with the membrane as a brown band. One: at the top of the arm of complex I a full square, NADH, leaves two red electrons, and seven dots lead down to the membrane. Two: ubiquinone takes the two electrons and moves in the membrane from complex I to complex III. Three: complex III passes the electrons one at a time to cytochrome c below it. Four: cytochrome c brings electrons to complex IV, where oxygen comes in from above and water leaves."}
The way of the electrons. Large red dots are electrons on the move, and small ones are the groups in the proteins that carry them. Two pairs from NADH are needed for one O₂ in the last panel.
:::
:::

So oxygen ends as water. That is the first half of the answer to our opening question.

Step 4 has to be done with care. A half-finished O₂, with one or two electrons too many, is one of the [[reactive-oxygen-species|reactive oxygen species]] that can harm a cell. Complex IV holds the oxygen fast between an iron and a copper atom until all four electrons are there [@rich2003].

What about FADH₂? It never leaves its enzyme, as Chapter 3 told. Succinate dehydrogenase is itself complex II, and it passes the two electrons on through its own iron and sulfur to ubiquinone. So succinate joins the line at the second stop, and it misses complex I.

## A staircase drawn to scale

@fig:m2-07-ladder shows the same line as a fall. This is the ladder of Chapter 3 with the machines added.

::: figure fig:m2-07-ladder {fig=m2-07-ladder width=1 alt="A staircase with a scale of volts on the left, from minus 0.4 at the top to plus 0.8 at the bottom. NADH stands at minus 0.32, ubiquinone at plus 0.05, cytochrome c at plus 0.25, oxygen with water at plus 0.82. Long arrows lead down through three plum boxes: complex I with four protons, complex III with four protons and complex IV with two protons. A short arrow through complex II joins ubiquinone from succinate at plus 0.03, with no proton."}
The chain as a staircase at pH 7. Each step is as high as its difference of potential [@nelson2021]. The boxes are the four complexes. The blue plus signs are protons, and the next section is about them.
:::

::: example ex:m2-07-what-a-step-is-worth (What is each step worth?)
Volume F2 gave the bridge: electrons, times the charge of a mole of them, times volts. For two electrons, one volt is worth $2 \times 96.485 \approx 193$ kilojoules per mole.

*Complex I,* from NADH to ubiquinone: $0.045 + 0.320 = 0.365$ volts, and $0.365 \times 193 \approx 70.4$ kilojoules per mole.

*Complex III,* from ubiquinone to cytochrome *c*: $0.254 - 0.045 = 0.209$ volts, and $0.209 \times 193 \approx 40.3$ kilojoules per mole.

*Complex IV,* from cytochrome *c* to oxygen: $0.816 - 0.254 = 0.562$ volts, and $0.562 \times 193 \approx 108.5$ kilojoules per mole.

*Together.* $70.4 + 40.3 + 108.5 = 219.2$ kilojoules per mole. That is the 220 of Chapter 3, now cut into three pieces.

*Complex II,* from succinate at +0.031 volts to ubiquinone: $0.045 - 0.031 = 0.014$ volts, and $0.014 \times 193 \approx 2.7$ kilojoules per mole. There is hardly any fall here to pay for work.
:::

These are standard values. In a working mitochondrion they shift, but the picture holds: three high steps and a flat one. Each high step is worth more than the 30.5 kilojoules of a mole of ATP at standard conditions. So for a long time people looked for the place in each complex where an ATP is made. Three steps, three ATP: it seemed to fit so well. Nobody found the place.
