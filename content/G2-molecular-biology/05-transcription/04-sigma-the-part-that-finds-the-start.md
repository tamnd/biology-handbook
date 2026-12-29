---
title: Sigma, the part that finds the start
---

In 1968 a student in the laboratory of James Watson at Harvard had made RNA polymerase purer than before. Richard Burgess had added one more step, a column of cellulose with phosphate groups on it. The old preparation gave some extra bands on a gel, and the new one did not. With the usual test DNA from calf thymus, the pure enzyme worked well [@burgess2021].

Then a colleague, Jeffrey Roberts, tried it on the DNA of phage lambda, taken out with care and in one piece. Nothing happened. Andrew Travers found the same with the DNA of phage T4. The purer enzyme did next to nothing on whole DNA. The less pure one worked.

## What the column had held back

Two samples of an enzyme differ in purity. One DNA works with both, the other only with the less pure one. What is in the dirt? And why does the calf DNA not care?

::: evidence ev:g2-05-sigma (What did the pure enzyme lack?)
*Question.* Is something in the old preparation needed for a start on whole phage DNA?

*Method.* Burgess and Travers took what had run through the column without sticking, and gave it back to the pure enzyme with DNA of phage T4. They measured how much RNA was made [@burgess1969; @burgess2021].

*Control.* The fraction by itself made no RNA. And on calf DNA the pure enzyme had been active, so it was not broken.

*Result.* With the fraction, the enzyme worked on T4 DNA again. The activity went along with one protein of about 80,000 grams in a mole on the gel of that time. They called it sigma.

*Rules out.* That the purer enzyme had been damaged by the column.

*Open.* Whether sigma chooses the place, or only helps the enzyme at any place.
:::

The DNA from calf thymus was full of breaks, as large DNA often is after rough treatment. At a break or a loose end the bare enzyme can start by itself. Whole DNA offers no such ends. So the test DNA of the first years had hidden the missing part. A test that always says yes tells you nothing.

::: definition def:g2-05-sigma (Sigma factor) {lean="none: a term of molecular biology"}
A **sigma factor** is a protein of bacteria that joins RNA polymerase, binds to the boxes of a promoter, helps to open the DNA there, and leaves after the start.
:::

The enzyme without sigma is called the *core* enzyme. It can join units, and it can move. It binds to any DNA, but it does not find the starts.

## Two hands on two boxes

@fig:g2-05-sigma shows what the later structures show in detail. Sigma lies along one side of the polymerase. One of its parts reaches into the major groove at the -35 box, where the edges of the base pairs can be felt without opening them. Another part takes hold of the -10 box, but only of *one* strand. Two letters of the coding strand, an A and a T, are flipped out of the helix into pockets of the protein [@zuo2015]. This fits only if the strands have come apart.

::: figure fig:g2-05-sigma {fig=g2-05-sigma width=1 alt="Three rows, each with a double blue DNA and plum RNA polymerases. Row a, without sigma: three polymerases sit at different places, none on the two pale boxes, and there is no RNA. Row b, with sigma-70: a dark piece with two feet joins the polymerase to the two boxes, and an orange RNA grows from the start. Row c, with sigma-32: the same body has a dotted dark piece and sits on two other boxes further to the right, where another RNA grows."}
The core enzyme sits anywhere (a). With one sigma it finds one kind of promoter (b), with another sigma another kind (c). A drawing, not to scale.
:::

So the two boxes have two characters. The -35 box is felt from outside, as double DNA. The -10 box is felt as an open strand. This also tells why the -10 box is made of A and T. Such pairs hold the strands together less well than G with C (Chapter 2, The double helix), so a stretch of them opens more easily. And the distance of about 17 pairs matters because the two hands of sigma are a fixed way apart. One turn of the helix has about ten pairs, so each letter more or less also turns the second box to another side.

## Exchange the sigma, exchange the genes

Now the open question of the first experiment. If sigma chooses the place, another sigma should choose other places. *E. coli* K-12 has seven of them [@burgess2021]. The one of daily life is sigma-70, named after its mass of about 70,000 grams in a mole.

Warm a culture from \qty{30}{°C} to \qty{42}{°C}, and the cells make more of a set of proteins that help other proteins to hold their shape. Alan Grossman and co-workers gave the core enzyme one single protein, sigma-32, in a test tube [@grossman1984]. With it the enzyme started at the promoters of heat genes. Not a trace of sigma-70 was needed. David Straus and co-workers saw in living cells that the amount of sigma-32 goes up for some minutes after the warming, and with it the making of the heat proteins [@straus1987].

::: compare cmp:g2-05-two-sigmas (Two sigmas of *E. coli*)
| | sigma-70 | sigma-32 |
| --- | --- | --- |
| Genes | those of daily life | those for heat |
| Amount | much, at all times | little, more for a time after warming |
| Core enzyme | the same | the same |
| Boxes | near TTGACA and TATAAT | others |
:::

A whole set of genes can be turned up by one protein. No gene of the set needs to know of the others. They have like boxes, and this is enough. The feet of the enzyme decide where the body goes.

## Sigma goes, the enzyme stays

Travers and Burgess showed in 1969 that one sigma can serve one core enzyme after another [@travers1969]. Once the RNA is a few letters long, it pushes against a part of sigma that lies in its way. The grip on the boxes loosens, and sigma falls off sooner or later. From then on the core enzyme holds the DNA by another means, and it does not need to feel any box.

::: misconception mis:g2-05-sigma-copies (Sigma makes the RNA)
Sigma is needed at the start, and so it sounds. But it joins no unit (@sec:sigma-the-part-that-finds-the-start). The core enzyme does the chemistry, before and after sigma has gone.
:::

The polymerases of a nucleus use no sigma. Other proteins find the starts there, and @sec:three-polymerases-in-a-nucleus tells of one that bends the DNA. First we follow the bacterial enzyme on its way.

::: check chk:g2-05-calf-dna
You buy pure RNA polymerase without sigma and test it on DNA that has been broken by stirring. It works well. A friend concludes that the enzyme needs no sigma. What do you say, and what do you test next?
:::

::: check chk:g2-05-more-sigma
Cells are changed so that they make much sigma-32 at \qty{30}{°C}. What do you expect for the heat proteins? What does this experiment add to the work in the test tube?
:::
