---
title: Two strands in opposite directions
---

Take a zip out of an old jacket and lay it on the table. Both rows of teeth point the same way. Now look at a road with two lanes. The two streams of cars run side by side, and each has its own direction. Is the double helix a zip or a road?

## A chain has a direction

First, what does direction mean for a molecule? In a chain of DNA a phosphate joins the third carbon of one sugar to the fifth carbon of the next. You know this [[phosphodiester-bond|phosphodiester bond]] from Volume F3. So a chain has two different ends. At one end stands a sugar whose fifth carbon is not joined to another sugar. We call it the 5' end, spoken "five prime". At the other end it is the third carbon, and this is the 3' end.

5'-GAT-3' and 5'-TAG-3' have the same three bases, and they are different molecules. By custom a sequence is written with the 5' end on the left, and a sequence with no marks is read in this way.

::: definition def:g2-02-antiparallel-strands (Antiparallel strands) {lean="none: a term for the arrangement of two chains"}
Two chains that lie side by side and run in opposite directions are **antiparallel strands**. In the double helix the 5' end of each strand lies beside the 3' end of the other.
:::

"Strand" is the usual word for one of the two chains in a helix, and we use it from here on.

## How would you test it?

Watson and Crick built their model with two opposite directions. The reason lay in a result of Franklin. The A form of DNA is a true crystal, and Franklin had found the kind of symmetry that it has. Crick knew this kind from work on haemoglobin and saw what it meant. If you turn the whole molecule upside down, it looks the same as before [@cobb2023]. With two arrows that both point up this is impossible, for after the turn both point down. With one up and one down it works. Try it with two pencils.

In 1961 a test came from chemistry, with DNA in solution. Think of all pairs of neighbours along a strand: AG, GA, TC and so on, sixteen kinds in all. Suppose that on one strand A is followed by G. On the other strand T stands opposite A, and C opposite G. If the strands run in opposite directions, the partner reads CT from its 5' end. If they run the same way, it reads TC (@fig:g2-02-directions).

::: figure fig:g2-02-directions {fig=g2-02-directions width=1 alt="Two rows. Upper row, opposite directions: under the strand with A and G the lower strand runs from right to left and reads C, T. Beside it stand pairs of dots on a scale of shares in percent: AG and CT fall together at 4.5, GA and TC lie at 6.5 and 6.1, GT and AC at 6.0 and 6.4. Lower row, the same direction: the lower strand reads T, C, and the dots are far apart: AG 4.5 and TC 6.1, GA 6.5 and CT 4.5, TA 1.2 and AT 3.1."}
Two rival models and what each predicts. Upper row: with opposite directions, AG on one strand means CT on the other, so the two must be equally frequent. Lower row: with the same direction, AG goes with TC. The dots show the shares that were measured in the DNA of a bacterium [@josse1961].
:::

So each model names pairs of numbers that must be equal, and the pairs are not the same ones.

::: evidence ev:g2-02-nearest-neighbours (Do the strands run in the same direction or in opposite ones?)
*Question.* Which way does each strand of DNA run beside its partner?

*What each idea predicts.* Opposite directions: AG is as frequent as CT, GA as TC, GT as AC. The same direction: AG as TC, GA as CT, TA as AT.

*Method.* John Josse, Dale Kaiser and Arthur Kornberg let an enzyme copy DNA in a tube from the four nucleotides. One of the four carried radioactive phosphorus. When the new DNA was cut on the other side of each phosphate, the phosphorus stayed with the *neighbour*. So it told which base stood before the marked one. Four such runs gave all sixteen shares [@josse1961].

*Control.* AA must equal TT, and CC must equal GG, in both models. This tests the method. In the DNA of a harmless relative of the tubercle bacillus AA was 2.4 percent and TT 2.6.

*Result.* In the same DNA the pairs of the first model agreed: 4.5 with 4.5, 6.5 with 6.1, 6.0 with 6.4 percent. The pairs of the second did not: 4.5 with 6.1, 6.5 with 4.5, 1.2 with 3.1.

*Rules out.* Strands that run the same way, in each DNA that they tested.

*Open.* The numbers are shares over a whole genome. They do not give the order of the bases in any one place.
:::

Look at TA and AT in these numbers: 1.2 and 3.1 percent. Why are they not equal in the first model? Because TA is its own partner. Write T, then A. Opposite stand A and T, and read backwards they give TA again. So the first model demands nothing here, and the second does.

## Write the partner

The rule for the partner has two steps. First write the complement below, letter by letter. The ends come out reversed, 3' on the left. Then turn the whole row round, so that 5' is on the left again.

::: example ex:g2-02-write-the-partner (The partner of a strand)
One strand is 5'-GATTACA-3'. What is its partner, written in the usual way?

*Step 1.* Write the complement under it: C under G, T under A, A under T, G under C.

| End | | | | | | | | End |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5' | G | A | T | T | A | C | A | 3' |
| 3' | C | T | A | A | T | G | T | 5' |

*Step 2.* Read the lower row from its 5' end, from right to left: 5'-TGTAATC-3'.

*Check.* The strand has three A, two T, one C and one G. So the partner must have three T, two A, one G and one C. It has.
:::

People who write programs for sequences call the result the *reverse complement*. The most common mistake is to stop after step 1 and to give the lower row with no marks at its ends.

Now try the rule on the DNA of the opening picture, 5'-CGCGAATTCGCG-3'. The complement is 3'-GCGCTTAAGCGC-5'. Read from its 5' end it is CGCGAATTCGCG, the same as before. So the crystal needed only one kind of strand: two copies of it pair with each other. Many proteins that grip DNA consist of two equal halves, and such a place suits them. You will meet GAATTC, the middle of this piece, in Chapter 13, Cutting and joining DNA.

::: check chk:g2-02-partner
Write the partner of 5'-ACCTGA-3' from 5' to 3'. Then compare it with your second prediction.
:::

::: check chk:g2-02-own-partner
Which of these is its own partner: 5'-GGATCC-3', 5'-GAAG-3', 5'-ACGT-3'? What must be true of the first and the last letter of any such sequence?
:::

The opposite directions have long results. The enzymes that copy DNA can add a new unit only at a 3' end. Chapter 3, Copying DNA, shows what this means for the second strand.
