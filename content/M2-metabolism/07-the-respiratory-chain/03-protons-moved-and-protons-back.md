---
title: Protons moved, and protons back
---

Put mitochondria in water with some salt, and leave them without oxygen for a while. Dip a pH meter in. Now squirt in a little water with oxygen in it. Within a second or two the water gets slightly more acid, and then the change dies away. No acid was added. Protons came out of the mitochondria while the electrons ran.

Peter Mitchell and Jennifer Moyle did such experiments in Cornwall in the 1960s [@mitchell1978]. They were testing an idea of Mitchell's that few people believed.

## The missing substance

For about twenty years biochemists had looked for a substance. Something must carry the energy from the falling electrons to ATP, as 1,3-bisphosphoglycerate does in glycolysis (Chapter 4, Splitting sugar). Nobody ever had it in a tube.

In 1961 Mitchell proposed that it could not be found because it is not a substance [@mitchell1961]. The chain moves protons from one side of the membrane to the other. The membrane does not let them back. So a difference builds up, more protons and more positive charge outside than inside, and ATP synthase makes ATP by letting them return. The Nobel Prize in Chemistry of 1978 was for this. How a complex moves a proton, what the [[proton-motive-force>]] is, and how ATP synthase turns, Volume M8 tells in full. Here you need only three facts: protons go out, they come back through the synthase, and there is no other good way back.

**Oxidative phosphorylation** is the making of ATP from ADP and phosphate that is paid for by electrons on their way to oxygen, with protons moved across a membrane in between. In [[substrate-level-phosphorylation]] a phosphate goes from one molecule straight to ADP, with no membrane.

## Ten out

How many protons go out? @fig:m2-07-protons-for-atp has the count on which most laboratories agree.

::: figure fig:m2-07-protons-for-atp {fig=m2-07-protons-for-atp width=1 alt="The membrane as a brown band with the matrix above. At the left complexes I, III and IV with blue arrows that point down, out of the matrix, marked 4, 4 and 2. At the right two ways back up: ATP synthase, marked 3, with a coin for ATP at its head, and a small round carrier for phosphate, marked 1. Under the left part stand ten protons, under the right part four protons."}
For one NADH ten protons go out of the matrix: 4 at complex I, 4 at III and 2 at IV. For one ATP about four come back: three through ATP synthase, and one with the phosphate that the synthase needs. Complex II moves none and is left out.
:::

- Complex I moves 4 protons for two electrons, complex III 4, and complex IV 2. That makes 10 for one NADH [@call2026].
- Electrons from FADH₂ miss complex I. So 4 and 2 are left, and that makes 6.

These numbers were hard to get, for the protons leak back while you count them. For complex I a paper of 2012 argued for 3 [@wikstrom2012], and later work held to 4 [@call2026]. In 1981 Marwan Al-Shawi and Martin Brand measured the whole chain in mitochondria of rat liver, as protons per atom of oxygen. They found 6.0 with an uncertainty of 0.2 when the fuel was succinate. For a fuel that fills NAD they found 8.3 with an uncertainty of 1.0 [@alshawi1981]. The first is the 6 of our count. The second is too uncertain to settle the question.

## Four back

And how many come back for one ATP? The synthase takes about 3. Then the delivery has to be paid: ADP and phosphate must come into the matrix, and ATP must go out. One carrier brings phosphate in together with a proton. Another trades ATP for ADP, and that costs charge. Together this comes to one more proton for each ATP [@watt2010]. So 4 is a round number to work with.

::: example ex:m2-07-from-protons-to-atp (From protons to ATP)
How many ATP does one NADH give, and how many does one FADH₂?

*NADH in the matrix.* Ten protons go out, and each ATP takes four: $10/4 = 2.5$.

*FADH₂.* Six protons go out: $6/4 = 1.5$.

*Half an ATP?* No enzyme makes half a molecule. But the protons of many NADH go into one common store outside the membrane, and the synthase draws from it. Two NADH fill the store with 20 protons, and 20 protons pay for 5 ATP. The 2.5 is an exchange rate. Had each complex made its own ATP, it would have to be a whole number.
:::

::: check chk:m2-07-only-complex-four
A dye hands electrons straight to cytochrome *c*. How many protons go out for two electrons, and how many ATP can that pay for?
:::

## What do the measurements say?

Test the count against the bench. Give mitochondria a known small amount of ADP, and measure how much oxygen they use until all of it has become ATP. The result is a ratio. The **P/O ratio** is the number of ATP made for each atom of oxygen that the chain turns into water. One atom of oxygen takes two electrons, so it stands for one NADH or one succinate.

Peter Hinkle went through the reports since 1937. Values of about 2.5 with NADH and 1.5 with succinate fit most of them, though somewhat lower ones, 2.3 and 1.4, could not be ruled out [@hinkle2005].

::: lab lab:m2-07-atp-per-oxygen (Three, or two and a half?) {kind=data data=atp-per-oxygen minutes=45}
*Question.* Do the measured ratios agree with the whole numbers 3 and 2 of the old books, or with 2.5 and 1.5?

*Your prediction.* Suppose that the true values are 3 and 2, and that each laboratory errs a little, up or down. How many of six values for NADH would lie above 3? How many would you expect above 3 if the true value is 2.5?

*Steps.*

1. Look at the table. The first ratio is for a fuel that gives its electrons to NAD.
2. Draw a line with marks from 1 to 3.2. Enter the NADH values as squares and the succinate values as diamonds.
3. Count how many squares lie above 3, and how many diamonds lie above 2.
4. Calculate the mean of each column, and the standard deviation (Volume F4).
5. Divide the mean for NADH by the mean for succinate. Compare it with 3/2 and with 10/6.

| Paper | Mitochondria | From NADH | From succinate |
| --- | --- | --- | --- |
| Hinkle and Yu, 1979 [@hinkle1979] | rat liver | 2.0 | 1.3 |
| Lemasters, 1984 [@lemasters1984] | rat liver | 2.71 and 2.61 | 1.71 |
| Beavis and Lehninger, 1986 [@beavis1986] | rat liver | 2.75 | 1.75 |
| Stoner, 1987 [@stoner1987] | beef heart | 2.5 | 1.5 |
| Hinkle and others, 1991 [@hinkle1991] | rat liver | 2.27 | 1.48 |

*From counts to an answer.* No square lies above 3 and no diamond above 2. If 3 were true and the errors went both ways, about three of six squares should lie above it. The chance that all six fall below by luck is $0.5^6 \approx 0.016$. The mean for NADH is 2.47 with a standard deviation of 0.29, and for succinate it is 1.55 with 0.18. So 2.5 lies close to the mean, and 3 almost two standard deviations away. The ratio of the means, $2.47/1.55 \approx 1.59$, lies between 1.5 and 1.67 and cannot tell the two apart.

*What could be wrong.* Leaky or damaged mitochondria always give too little ATP and never too much. Somebody who defends 3 can use this. Two of the papers share an author, the values of 1986 are the middle of two limits, and five papers are few.
:::

@fig:m2-07-po-data has the drawing that you should get in step 2.

::: figure fig:m2-07-po-data {fig=m2-07-po-data width=1 alt="A chart with five rows, one for each paper from 1979 to 1991, and an axis of ATP for each oxygen atom from 1 to 3.2. Black squares for electrons from NADH lie between 2.0 and 2.75. Open diamonds for electrons from succinate lie between 1.3 and 1.75. Dashed lines mark the old whole numbers 2 and 3, full grey lines mark 1.5 and 2.5. No point reaches its dashed line."}
Eleven published ratios. Dashed lines are the old whole numbers, and full lines are 1.5 and 2.5. The bars are the uncertainty or the limits that a paper gives. Where there is no bar, the abstract that we read gives none.
:::
