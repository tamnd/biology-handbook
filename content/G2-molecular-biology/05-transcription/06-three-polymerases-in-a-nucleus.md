---
title: Three polymerases in a nucleus
---

In 1969 Robert Roeder, a student with William Rutter in Seattle, took nuclei from embryos of a sea urchin and set free the RNA polymerase in them. A solution of protein ran down a column of small charged beads. Then salt washed the proteins off, a little more salt from glass to glass. In each glass Roeder measured how much RNA was made. For one enzyme there should be one hill in the graph.

There were three. In nuclei from the liver of rats there were also more hills than one [@roeder1969; @roeder2019]. The three got the numbers I, II and III, in the order in which they left the column.

## Three enzymes, three kinds of work

Three hills can be three enzymes. They can also be one enzyme in three states, for instance with a piece lost. What decides is whether they do different work in the nucleus.

One tool came from a mushroom. Alpha-amanitin, a poison of the death cap *Amanita phalloides*, blocks polymerase II and leaves I and III at work at the same low amount [@lindell1970]. With it and with other tests the work was shared out (@fig:g2-05-three-polymerases).

- *Polymerase I* makes one long RNA from which the large RNAs of the ribosome are cut. It works in the nucleolus.
- *Polymerase II* makes the messages for proteins, and some other RNA.
- *Polymerase III* makes small RNAs in great number: transfer RNA and the 5S RNA of the ribosome.

::: figure fig:g2-05-three-polymerases {fig=g2-05-three-polymerases width=1 alt="Panel a: three plum bodies with the numbers I, II and III. Under I stands: large RNAs of the ribosome. Under II: messages for proteins. Under III: transfer RNA, 5S RNA. Panel b: a line of DNA from place -120 to place 20 with four boxes: two boxes CACCC near -103 and -88, one box CCAAT near -74, one box TATA near -29. A bent arrow at place 1 points to the right."}
(a) Three RNA polymerases of a nucleus and what they make. (b) The DNA before the human gene for beta-globin, to scale, with four boxes that polymerase II needs help from.
:::

The three are relatives. They share some of their parts, and their core has the shape of the bacterial enzyme. Patrick Cramer, David Bushnell and Roger Kornberg showed this for polymerase II of yeast with a structure of ten of its twelve parts [@cramer2001]. The chemistry is the same in all: a template, triphosphates, growth at the 3' end. What differs is the way to the start.

## A gene that you know

The gene for human beta-globin gives half of the chains of the [[haemoglobin>]] in your red cells. Chapter 4, Genes and proteins, has its most famous fault. Here is the coding strand around its start, from place -40 to place 10 [@ensembl2026].

```text
        place -40                                place 1
5'-     GGGCTGGGCATAAAAGTCAGGGCAGAGCCATCTATTGCTT ACATTTGCTT     -3'
```

You find no TTGACA here and no TATAAT. But look at the places from -32 to -26. There stands CATAAAA. It is a *TATA box*, named after the letters TATAAA that are common in many genes of animals and plants. Further upstream lie CCAAT at -76 to -72, and the word CACCC twice, at -105 to -101 and at -90 to -86.

Which of these letters matter? Nobody can tell by looking. So Richard Myers, Kit Tilly and Tom Maniatis changed them one by one.

::: evidence ev:g2-05-globin-letters (Which letters of a globin promoter count?)
*Question.* Which single letters before the gene for beta-globin does the start need?

*Method.* The authors made more than 100 single changes in the promoter of a beta-globin gene of the mouse. They brought each changed gene into human cells in culture and measured the message with its right start [@myers1986].

*Control.* The gene with the unchanged promoter was read under the same conditions. And most of the changes served as a control for the others, since they did nothing.

*Result.* Changes lowered the message in three places only: in a CACCC box, in the CCAAT box and in the TATA box. Two changes beside CCAAT raised it about threefold.

*Rules out.* That the distance to the gene is all that counts, or that each letter counts a little.

*Open.* The cells in culture were no red cells. What a developing red cell adds is not seen here.
:::

Nature made one of these tests in people. In some families the A at place -28 is a G, so the box reads CATAGAA. Stuart Orkin and co-workers put this gene into cells in culture and found from three to five times less message [@orkin1983]. People with the change can have too little beta-globin, one form of the disease *thalassaemia*. The protein itself is without fault. A gene can fail because it is *read* too little.

## A bend instead of a sigma

Polymerase II finds no start by itself. First a protein that binds the TATA box sits down on the DNA. It is called TBP, for "TATA-binding protein". It lies on the DNA like a saddle and bends it by about 90 degrees. Other proteins gather around the bend, and with them comes the polymerase. The start then lies about 30 pairs downstream of the box [@schier2020].

So a group of proteins does here what sigma does in a bacterium: it feels a place on the closed DNA, brings the enzyme to it, and helps to open the strands. These helpers for every gene are the *general transcription factors*.

The TATA box became famous because the first genes that people studied had one. Beta-globin is such a gene. But when Chuhu Yang and co-workers searched all human genes, only about 24 percent had something like it, and only a tenth of these had the exact word [@yang2007]. Most human genes start with the help of other short words, or from a region with several starts. The example that taught us the rule is not the typical case.

## What a bacterium does not need

A bacterial gene with a good promoter is on, unless something holds it off. A human gene is mostly off, unless many proteins bring it on. Its DNA is wrapped on proteins, and the boxes CCAAT and CACCC are addresses for proteins that are present in some cells and absent in others. Why do your red cells make beta-globin and your skin cells not, with the same gene in both? Chapter 11, Gene control in eukaryotes, takes up this question.

And the RNA that leaves polymerase II is not yet a message. It gets a cap and a tail, and long pieces are cut out of its middle. Of the 1,608 letters of the beta-globin gene, 628 are left, with the tail not counted. Chapter 6, RNA processing, tells how.

::: compare cmp:g2-05-bacterium-nucleus (Transcription in a bacterium and in a nucleus)
| | *E. coli* | Human nucleus |
| --- | --- | --- |
| RNA polymerases | one core enzyme | three: I, II and III |
| What finds the start | sigma, at the -35 and -10 boxes | general transcription factors, some genes with a TATA box |
| Where ribosomes begin | on the growing message | outside the nucleus, on the finished message |
| One message holds | often several genes | mostly one gene |
| How long the polymerase works | seconds to a few minutes | minutes to many hours |
:::

::: check chk:g2-05-three-tests
In cells in culture polymerase I is blocked for a short time. Which RNA is missing first, and why do the proteins not stop at once?
:::

::: check chk:g2-05-minus-28
A change at place -28 lowers the amount of beta-globin, but no chain has a wrong amino acid. Explain both halves of the sentence.
:::
