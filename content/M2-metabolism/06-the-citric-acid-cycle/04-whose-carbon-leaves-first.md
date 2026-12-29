---
title: Whose carbon leaves first?
---

A volunteer rests while a solution of acetate flows slowly into a vein. Acetate is the acid of vinegar without its proton, and blood holds a little of it all the time. This acetate has one special property. In each molecule one of the two carbon atoms is heavy, carbon-13. The breath is collected, and an instrument measures how much of the heavy carbon comes out as carbon dioxide.

This is done twice. Once the heavy atom is the first carbon of acetate, the one with the oxygens. The other time it is the second, the methyl carbon. A cell turns acetate into acetyl-CoA, and both kinds enter the ring by the same door. If the ring burned each acetyl group whole, both times would give the same result. They did not.

::: evidence ev:m2-06-two-marked-acetates (Do the two carbons of an acetyl group leave together?)
*Question.* Does it matter which carbon of an acetyl group is marked?

*Method.* Robert Wolfe and Farook Jahoor let marked acetate flow into the blood of six volunteers and measured the marked carbon dioxide in their breath. In dogs they gave both kinds at the same time, one with carbon-13 and one with carbon-14 [@wolfe1990].

*Control.* The two kinds were given on two occasions to people, and side by side to each dog. So a difference between two bodies cannot explain a difference between two marks.

*Result.* In the volunteers 81.2 ± 6.5 % of the mark came out as carbon dioxide when it was on carbon 1, and 53.1 ± 7.4 % when it was on carbon 2. In the dogs it was 75.9 ± 2.5 % and 40.8 ± 1.9 %. Behind each ± stands the standard error.

*Rules out.* That the two carbons of an acetyl group leave the body together. A later study gave marked acetate to five volunteers. It found twice as much of the mark in the breath from carbon 1, and four times as much in the glucose of the blood from carbon 2 [@pouteau1998].

*Open.* The numbers do not say in which turn a carbon leaves.
:::

## Follow the two atoms

Call the carbon with the oxygen the *carbonyl* carbon, and the other one the *methyl* carbon. In our figures the methyl is red and the carbonyl black. Now go round the ring with them.

*First turn, steps 1 to 4.* The two sit together at one end of citrate. The gas of step 3 and the gas of step 4 come from the other end, from carbons that belonged to oxaloacetate. So none of the gas of the first turn is marked. That answers the second question of your predictions.

*Step 5.* Coenzyme A leaves, and succinate is free. Turn a drawing of succinate round by half a turn: it looks the same. No enzyme can tell afterwards which end was new. So the methyl carbon is with equal chance on one or the other of the two middle places, and the carbonyl carbon is at one or the other end.

*End of the first turn.* Oxaloacetate has a row of four carbons: end, middle, middle, end. The red atom is in one of the two middles, half and half. The black atom is at one of the two ends, half and half.

*Second turn.* The gases are the two ends of oxaloacetate, one at step 3 and one at step 4. So the black atom goes, wherever it was. The red atom stays. But one of the old middles becomes an end of succinate, and the other stays a middle. After the shuffle the red atom is in each of the four places with a chance of one quarter.

*Third turn.* The ends leave again, and with them half of the red. Half stays, and is spread over four places again. From now on each turn takes half of what is left.

@fig:m2-06-three-turns has the whole story.

::: figure fig:m2-06-three-turns {fig=m2-06-three-turns width=1 alt="From left to right: oxaloacetate as a column of four open discs, an acetyl group with a red methyl disc and a black carbonyl disc that joins it, and then three round arrows for turns 1, 2 and 3, each followed by the column of oxaloacetate after it. Over each round arrow stand the two carbon dioxides that leave: two open discs in turn 1, two half black discs in turn 2, two discs with a red quarter in turn 3. After turn 1 the ends of the column are half black and the two middle discs half red. After turn 2 all four have a red quarter. After turn 3 all four have a red eighth. Under the columns the sums still in the ring: red 1, 1 and one half, black 1, 0 and 0."}
Two marked carbons through three turns. Each column is oxaloacetate, and the filled part of a disc is the chance that the marked atom is there. Red: the methyl carbon. Black: the carbonyl carbon. Fresh acetyl groups of the later turns carry no mark and are not drawn.
:::

## The rule, with its proof

::: proposition prop:m2-06-label-after-n-turns (The label after n turns)
Let one marked acetyl group enter the ring at the start of turn 1. Assume that succinate turns both ways round with equal chance, and that no carbon leaves by a side road. Then the share of a methyl label that is still in the ring after $n$ turns is $1$ for $n \le 2$ and $(1/2)^{n-2}$ for $n \ge 2$. The share of a carbonyl label is $1$ after the first turn and $0$ after the second.
:::

::: proof
Describe oxaloacetate by two numbers: $m$, the chance that the label is on one of the two middle carbons, and $e$, the chance that it is on one of the two ends.

*One turn.* The two end carbons leave as carbon dioxide, so $e$ is lost. Of the two middle carbons, one becomes an end of succinate and the other a middle carbon. Free succinate has two ways round with equal chance. If the label on the middle carbons is spread evenly, one half of $m$ goes to the ends and one half stays in the middle. So after the turn $m' = m/2$ and $e' = m/2$, and the shuffle of succinate spreads each of them evenly again.

*The first turn.* The two carbons of the acetyl group do not leave. The methyl carbon becomes a middle carbon of succinate, so a methyl label gives $m_1 = 1$ and $e_1 = 0$. The carbonyl carbon becomes an end, so a carbonyl label gives $m_1 = 0$ and $e_1 = 1$. Both are spread evenly by succinate.

*Carbonyl.* In the second turn $e_1$ leaves, and $m_1 = 0$ gives nothing new. So the share is $1$ after the first turn and $0$ after the second and all later ones.

*Methyl.* After the first turn the share is $m_1 + e_1 = 1$. From $m_1 = 1$ and $m_{n+1} = m_n/2$ it follows that $m_n = (1/2)^{n-1}$. For $n \ge 2$ also $e_n = m_{n-1}/2 = (1/2)^{n-1}$. The sum is $m_n + e_n = 2 \times (1/2)^{n-1} = (1/2)^{n-2}$, and for $n = 2$ this is $1$.
:::

The proof makes sure that the counting is right. It cannot make sure that a cell does what the model says. In a cell carbon does leave by side roads (Section 6). That is one reason why only half of the methyl label came out in the breath of the volunteers.

::: example ex:m2-06-how-long-it-stays (How many turns does a carbon stay?)
*Carbonyl.* It always leaves in turn 2. It stays for two turns.

*Methyl.* From turn 3 on it is like tossing a coin until heads comes up, and that takes two tosses on average. So it stays for $2 + 2 = 4$ turns in the mean.

*For one glucose.* Carbons 3 and 4 leave at the door. Carbons 2 and 5 become carbonyl carbons and leave in the second turn. Carbons 1 and 6 become methyl carbons and leave from the third turn on.
:::

::: simulation sim:m2-06-carbon (Where a labelled carbon goes) {sim=carbon}
The program `carbon` puts one labelled carbon into an acetyl group and follows it through the citric acid cycle. In each turn the two carbons at the ends of oxaloacetate leave as carbon dioxide. Succinate is symmetric, so the next enzyme takes it either way round, each with chance one half. The program first calculates the shares as exact fractions. A label on the carbonyl carbon is all there after one turn and gone after the second. A label on the methyl carbon is all there after two turns, and then 1/2, 1/4 and 1/8 are left after the turns 3, 4 and 5. After 8 turns 1.56 percent is left. The program then follows 10,000 single molecules with the random seed 20270101 and throws a coin for each one. After the turns 3, 4 and 5 it counts 50.10, 24.47 and 12.05 percent. It writes the table to `sims/M2/carbon/out/`.

*What it leaves out.* The model counts turns and knows no time. In a real mitochondrion the molecules are not all in the same turn. Carbon also leaves the cycle for amino acids and glucose and comes in again, and the default run has none of this.

*What to change.* In the folder `sims`, run `go run ./M2/carbon -turned 0`, as if an enzyme could tell the two ends of succinate apart. The methyl label is then whole after two turns and gone after the third, so the halving is the mark of a symmetric molecule. Then run it with `-leave 1/10`: a tenth of the oxaloacetate leaves for other paths in each turn. Say first what is left of the carbonyl label after one turn. At last run it with `-molecules 20` and see how far chance can move so few molecules from the exact shares.
:::

## Do it by hand

::: lab lab:m2-06-carbons-on-paper (Two counters and a coin) {kind=home kit=kitchen hazard=0 minutes=30 days=1 replicates=10 people=none control="A second counter for the carbonyl carbon, which must leave in turn 2 each time"}
*Question.* Does chance on paper give the shares of the proposition?

*Your prediction.* Ten methyl counters start. How many are still on the paper after two, three and four turns? Write it down.

::: safety
This lab has no hazard. Small counters can be swallowed: keep them from small children and pets.
:::

*You need.* A sheet of paper, one red and one black counter (buttons will do), a coin, and a table with ten rows and four columns.

*Steps.*

1. Draw four boxes in a column: end A, middle A, middle B, end B. This is oxaloacetate.
2. Turn 1. Toss the coin once for the whole molecule. Heads: red goes to middle A and black to end A. Tails: red goes to middle B and black to end B.
3. Next turn. A counter in an end box leaves the paper as carbon dioxide. Write down the turn.
4. A counter in middle A stays a middle carbon. A counter in middle B becomes an end carbon. Toss the coin for the molecule. A middle carbon goes to middle A with heads and to middle B with tails. An end carbon goes to end A with heads and to end B with tails.
5. Go on until four turns are done or both counters have left. That is one molecule.
6. Do ten molecules.

*Analysis.* Count how many red counters are on the paper after each turn, and divide by ten. The proposition says 1, 1, 0.5 and 0.25. With ten molecules the third value will often lie between 0.3 and 0.7.

*What could be wrong.* You toss twice for one molecule, once for each counter. Then the two atoms are no longer in one molecule.

*Cleaning.* Put the counters back into their box.

*Next.* Add a side road. In every turn roll a die for the molecule, and with a six the whole molecule leaves the ring for something else. How does the share of red carbon dioxide change?
:::

::: check chk:m2-06-second-glucose-carbon
A glucose is marked at carbon 2. In which reaction and in which turn does the mark leave?
:::

::: check chk:m2-06-if-succinate-had-a-front
Suppose an enzyme passed succinate on without letting it go, always the same way round, so that the acetyl end of succinate becomes the end that leaves in step 3 of the next turn. When would the carbonyl carbon leave? And would the methyl carbon still halve in each turn?
:::

Marked atoms settled this. Yet when marked atoms first came to the ring, they nearly brought it down.
