---
title: Two carbons and a borrowed one
---

Look at the numbers of one goose. Persoz called it number 9. At the end 1.67 kilograms of fat lay in it. The goose that had been killed at the start held 0.31 kilograms. So number 9 had gained about 1.36 kilograms in less than a month [@persoz1844].

::: estimate est:m2-12-oil-in-the-goose (Could the fat be the oil of the maize?)
*The food.* The nine geese got 494 grams of maize a day on average, and none was fed for longer than 24 days. That makes at most $0.494 \times 24 = 11.9$ kilograms.

*The oil.* The best maize that Persoz measured held 7.85 percent of oil: $11.9 \times 0.0785 = 0.93$ kilograms.

*The gap.* The goose gained $1.67 - 0.31 = 1.36$ kilograms of fat. Even if it kept every drop of the oil, $1.36 - 0.93 = 0.43$ kilograms are left, and no fat in the food can explain them.

*Read it with care.* Fat that you cut out with a knife also holds some water and protein. And we used the mean meal, not that of goose 9. So one goose does not settle it. But Persoz found the gap in goose after goose, and some of the oil even left with the droppings.
:::

So a goose makes fat, and maize is mostly starch. The starch becomes glucose, the glucose becomes pyruvate, and pyruvate becomes [[acetyl-coa]], two carbon atoms on a carrier. To make fat, the cell has to join such twos into a row. Two things stand in the way.

## The wrong side of the wall

The first is a wall. Acetyl-CoA is made from pyruvate in the matrix of the [[mitochondrion>]]. Fatty acids are made in the cytosol. Between them lies the inner membrane, and acetyl-CoA has no gate there.

The cell sends the two carbons across in another form. In the matrix acetyl-CoA joins with oxaloacetate, as in the first step of the [[citric-acid-cycle]], and gives citrate. When the cell has plenty of ATP the cycle runs slowly, and citrate piles up. For citrate there is a gate [@zara2022]. @fig:m2-12-citrate-road follows it.

::: figure fig:m2-12-citrate-road {fig=m2-12-citrate-road width=1 alt="Two rooms with a membrane between them. In the matrix, pyruvate gives acetyl-CoA, which joins with oxaloacetate to citrate. A thick arrow takes citrate up into the cytosol. There it falls into acetyl-CoA, which goes on to fat, and oxaloacetate. This becomes malate and pyruvate, which go back."}
Two carbon atoms cross the wall inside citrate. The thick arrow is their road. The thinner arrows take the empty carrier back.
:::

In the cytosol an enzyme cuts citrate into the same two parts again:

citrate + coenzyme A + ATP → acetyl-CoA + oxaloacetate + ADP + phosphate

One ATP pays for the cut. Oxaloacetate now sits on the wrong side. It takes two electrons from NADH and becomes malate. Malate can go back into the matrix, for the gate of citrate swaps the one for the other. Or it goes a longer way: it gives two electrons to NADP and loses a carbon dioxide, and pyruvate returns through its own gate [@zara2022].

The longer way pays with something that we shall need: [[nadph|NADPH]]. This is the carrier of electrons for building, and Chapter 10, The other path for sugar, tells where the rest of it comes from.

::: check chk:m2-12-across-the-wall
A poison closes the gate for citrate. Which part of the way from glucose to fat still runs?
:::

## A gas that is needed and not found

The second thing is chemical. To join two acetyl groups is a [[claisen-condensation]], and its balance lies far on the side of the pieces (Volume F3). Beta oxidation runs this step in the direction of cutting. So around 1950 it was a fair guess that a cell makes fat by running beta oxidation backwards.

At the University of Wisconsin Salih Wakil and co-workers purified the enzymes of pigeon liver that make fat, and found something that did not fit. Nothing happened without bicarbonate, the form that carbon dioxide takes in water [@brady2010; @gibson1958]. Beta oxidation needs no such thing. So they marked the carbon atom of bicarbonate, let the enzymes work, and looked for the mark in the fat. None of it was there [@gibson1958].

Stop here and think. The gas is needed, and yet its carbon does not stay. What could it be doing? Write down two ideas before you read on.

- *It is only a bath.* Bicarbonate holds the pH, and any other buffer would do.
- *It switches the enzyme on.* It binds, and takes no part in the reaction.
- *It is borrowed.* It joins a molecule on the way, and leaves again in a later step.

If the last is right, there must be a molecule on the way that has one carbon atom more than an acetyl group. Make this molecule by itself, give it to the enzymes, and the fat should appear, even when the first step cannot run.

::: evidence ev:m2-12-the-borrowed-carbon (Is there a molecule with a borrowed carbon?)
*Question.* Does carbon dioxide join an acetyl group on the way to fat and leave again?

*Method.* The molecule to test was [[malonyl-coa|malonyl-CoA]], an acetyl-CoA with one carbon dioxide more. Roscoe Brady made it with an extract of pig heart, and gave it to the liver enzymes that make fat [@brady2010]. Eugene Barron, Craig Squires and Paul Stumpf did a sharper test with enzymes from avocado. They used avidin, the protein of egg white that grips biotin and does not let go, for the enzyme that adds carbon dioxide works with biotin [@barron1961].

*Control.* The same enzymes, with the same avidin, got either marked acetyl-CoA or marked malonyl-CoA. If avidin harmed the whole machine, both would fail.

*Result.* With malonyl-CoA the liver enzymes made long chains fast [@brady2010]. In the avocado extract avidin cut the use of acetyl-CoA sharply. The use of malonyl-CoA was almost untouched [@barron1961].

*Rules out.* A mere bath and a mere switch. The step with biotin comes first and makes malonyl-CoA, and all later steps can do without it. It also rules out beta oxidation in reverse, which has no malonyl-CoA in it.

*Open.* These are enzymes in a tube. How much fat a living body makes on this road has to be measured there (Section 3).
:::

::: definition def:m2-12-malonyl-coa (Malonyl-CoA) {lean="none: a term of biochemistry"}
**Malonyl-CoA** is acetyl-CoA with a carbon dioxide added to the far carbon of its acetyl group. It has three carbon atoms on coenzyme A, and it gives two of them to a growing chain.
:::

The enzyme is called acetyl-CoA carboxylase. Its biotin is a long arm: at one end of the enzyme the arm takes a carbon dioxide from bicarbonate, and ATP pays for that. Then it swings over and hands the carbon to acetyl-CoA (Volume M1, Helpers). In sum:

acetyl-CoA + HCO₃⁻ + ATP → malonyl-CoA + ADP + phosphate + H⁺

## Why borrow a carbon?

@fig:m2-12-borrowed-carbon follows the mark, and @mech:m2-12-a-carbon-comes-and-goes gives the steps.

::: mechanism mech:m2-12-a-carbon-comes-and-goes (A carbon that comes and goes)
1. *It is put on.* ATP is spent, and a carbon dioxide joins the far carbon of an acetyl group. The piece now has three carbon atoms.
2. *It meets the chain.* The piece lies beside the end of a growing chain, which hangs on another sulfur atom.
3. *It leaves.* The carbon dioxide breaks off. The two electrons of its bond stay with the middle carbon, and this carbon attacks the end of the chain at once. The chain is two longer, and the borrowed carbon goes free.

::: figure fig:m2-12-borrowed-carbon {fig=m2-12-borrowed-carbon width=1 panels=3 alt="Three panels. One: the marked carbon of carbon dioxide, a full disc, joins a piece of two carbon atoms. Two: the piece of three lies beside the end of a growing chain. Three: the chain has two more carbon atoms, and the full disc has left."}
The full disc is the marked carbon. It is the last to come and the first to go.
:::
:::

So the balance has moved. A gas goes off in the step that joins, and it does not come back. An ATP was spent one step earlier, and its push is used now. Think of a spring that is pressed in one room and let go in the next. Here nothing is squeezed: what is stored is a bond that breaks easily.

This also solves the riddle. The carbon atom that comes with bicarbonate is the same one that leaves. It is needed at each step, and the fat holds none of it.

::: example ex:m2-12-where-the-marks-end (Where do the marks end?)
Palmitate has sixteen carbon atoms. Chemists number them from the acid end, so the acid carbon is 1 and the last one is 16. The chain grows at the acid end: each new piece pushes the older ones away from it. So the first acetyl group, which begins the chain, ends as carbons 15 and 16.

*Mark the acid carbon of all acetate.* In each piece it lies nearer to the acid end. The marks stand at 1, 3, 5 and so on to 15: eight marks.

*Mark the methyl carbon.* The marks stand at 2, 4, 6 and so on to 16.

*Mark the bicarbonate.* No mark anywhere.

*A check.* Eight odd places and eight even ones make sixteen.
:::

::: check chk:m2-12-extract-without-gas
You bubble a gas without carbon dioxide through an extract that makes fat, until all bicarbonate is gone. Then you add malonyl-CoA and all else that is needed. Is fat made? For how long?
:::

One piece is on, and the chain has four carbon atoms. But at its third carbon there is still an oxygen, and fat has none there. Which tool takes it away, and who carries the chain to the tool?
