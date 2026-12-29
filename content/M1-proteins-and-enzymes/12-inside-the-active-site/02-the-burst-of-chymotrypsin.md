---
title: The burst of chymotrypsin
---

Pour a colourless liquid into a colourless liquid, and the mixture turns yellow. The first liquid holds chymotrypsin. The second holds *p*-nitrophenyl acetate, a small ester: an acetyl group on the oxygen of nitrophenol. When the ester is cut, nitrophenol comes free, and in a slightly basic solution it is yellow. So the colour counts the bonds that were cut.

Brian Hartley and B. A. Kilby published their work with such esters in 1954 [@hartley1954]. An ester is easier to cut than a peptide bond, and the reaction is slow enough and coloured enough to be watched from its first moments.

## Fast, and then slow

You expect the yellow to grow at a steady rate as long as there is plenty of substrate. It does not begin like that. The colour jumps at once, and only then climbs in a slow straight line, as in @fig:m1-12-burst. The jump is called the burst. A later study at pH 8.0 and 25 °C found the same shape, in the colour and in the heat of the reaction [@nakamura1979].

In the ideal case the jump is one molecule of nitrophenol for each molecule of enzyme.

What can that mean? If the enzyme cut the ester in one step and was free at once, the first round would be like the hundredth, and there would be no jump. So a round must have two parts: a fast one that sets the yellow free, and a slow one that must be over before the next round can start. In the first instant all enzyme molecules do the fast part together. Then each of them is stuck in the slow part, and the yellow has to wait for it.

::: figure fig:m1-12-burst {fig=m1-12-burst width=1 alt="Panel a: a graph of nitrophenol against time from 0 to 20 seconds. The curve rises steeply to about 20 micromoles per litre, then climbs in a straight line to 32. A dashed line carries the straight part back to 20 at time zero, and a bracket marks this height as the burst. Panel b: in the fast step the acetyl group moves to the enzyme and yellow nitrophenol leaves. In the slow step water comes and acetate leaves, and the enzyme is free again."}
(a) The shape of a burst, an example with made-up numbers: 20 micromoles per litre of enzyme and plenty of ester. (b) The reading of the curve in two steps. The enzyme is plum, the acetyl group blue. Not to scale.
:::

## Reading the curve

The product at any moment is the burst plus the slow rate times the time. Written for the straight part of the curve,

$$[\mathrm{P}] = B + v\,t$$

where $[\mathrm{P}]$ is the amount of nitrophenol in a litre, $B$ is the height of the burst and $v$ is the slope of the straight part.

::: example ex:m1-12-burst-sum (Two numbers from one curve)
Take the made-up curve of @fig:m1-12-burst. The straight part runs from 26 micromoles per litre at 10 seconds to 32 at 20 seconds. The slope, in micromoles per litre in a second, is

$$\frac{32 - 26}{20 - 10} = 0.6$$

Carry the line back to time zero, and the height of the burst is $26 - 0.6 \times 10 = 20$ micromoles per litre. There were 20 micromoles per litre of enzyme, so each enzyme molecule made one yellow molecule in the burst. In the straight part each enzyme makes $0.6/20 = 0.03$ molecules in a second, so one full round takes about $1/0.03 \approx 33$ seconds.
:::

The burst has a second use: it counts the working active sites, also when a part of the enzyme is dead.

## What is stuck to the enzyme?

After the fast step the yellow nitrophenol is gone, but the acetyl group has not come out as acetate. It must still be on the enzyme. This guess can be tested, because an acetyl group can be labelled with radioactive carbon. In acid the slow step is much slower, and the enzyme with its label can be taken out and kept. A paper of 1955 has this compound as its title: acetyl-chymotrypsin [@balls1955].

::: definition def:m1-12-acyl-enzyme (Acyl-enzyme) {lean="none: a name of a kind of molecule"}
An **acyl-enzyme** is an enzyme with an [[acyl-group|acyl group]] of its substrate joined to one of its side chains by a covalent bond. It is an intermediate: one step of the reaction makes it, and a later step cuts it.
:::

But a compound that can be put in a bottle may be a side product. If it is on the path from substrate to product, it must fall apart fast enough.

::: evidence ev:m1-12-acetyl-path (Is acetyl-chymotrypsin on the path?)
*Question.* Does the enzyme go free again by losing the acetyl group to water in one step, and as fast as the whole reaction needs?

*Method.* Acetyl-chymotrypsin with radioactive carbon was brought to pH 6. The authors followed four things in time: the label on the enzyme, the free acetate, the return of the activity, and the rate at which the enzyme splits *p*-nitrophenyl acetate [@riddles1978].

*Control.* The four are measured in different ways. With a hidden further stage, the acetate or the activity would come back later than the label leaves.

*Result.* All four gave the same rate within the error of the measurement.

*Rules out.* An acetyl group that sits on the enzyme as a slow side product, and a further long-lived stage between acetyl-enzyme and free enzyme.

*Open.* The rates do not say which atom of the enzyme carries the group. For a peptide the step that limits the rate can be another one.
:::

In 1991 the acyl-enzyme was also weighed. In a mass spectrometer chymotrypsin was heavier during the reaction than before and after it, by the mass of the acyl group [@ashton1991].

So the enzyme does not press water against the bond. It takes the acyl group *onto itself*, and only then gives it to water. This is covalent catalysis, and the whole reaction is two acyl transfers in a row. The atom that takes the group is the oxygen of one serine, number 195 in the chain. Chymotrypsin has 26 other serines, and they do no such thing. What does number 195 have that they lack?

::: check chk:m1-12-half-enzyme
You repeat the experiment of @fig:m1-12-burst with half as much enzyme and the same ester. What happens to the height of the burst, and what to the slope of the straight part?
:::

::: check chk:m1-12-no-burst
With another substrate chymotrypsin shows no burst, though the acyl-enzyme is formed as before. Which step must be the slow one now?
:::
