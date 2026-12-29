---
title: Copy and paste
---

A yeast cell has a kind of element called Ty, about 6,000 base pairs long. Its genes look like those of a retrovirus, with a reverse transcriptase among them. But no virus comes out of a yeast cell. Does Ty move as RNA? You cannot see it do so. You can set a trap for it.

## An intron as a trap

Think of what you know from Chapter 6, RNA processing. An [[intron]] is cut out of RNA and never out of DNA. So whoever travels with an intron and arrives without it has been RNA on the way.

Jef Boeke, David Garfinkel, Cora Styles and Gerald Fink used this in 1985 [@boeke1985]. They took a Ty element, put an intron into it, and set it behind a promoter that they could switch on with the sugar galactose. Then they let yeast cells grow and looked for new copies elsewhere in the genome. @fig:g2-14-intron-test shows what each idea expects.

::: figure fig:g2-14-intron-test {fig=g2-14-intron-test width=1 alt="Above: a bar of DNA, an element with an intron drawn as a thin line between two boxes. Two ways lead down. Left way, as DNA: the element is cut out or copied as DNA, and the new copy still has its intron. Right way, as RNA: an orange RNA with the intron, then the RNA without it, then a DNA copy without the intron at the new place. A mark says that the new copies in yeast looked like those at the right."}
The trap. If Ty moves as DNA, the intron comes along. If it moves as RNA, the intron is spliced out and is missing at the new place. In the yeast cells it was missing.
:::

::: evidence ev:g2-14-intron-trap (Ty has been RNA on the way)
*Question.* Does the element move as DNA or through RNA?

*Method.* A Ty element with a piece of DNA that holds an intron was put on a [[plasmid]] behind a promoter that works with galactose. New copies in the chromosomes were collected, and their DNA was examined.

*Control.* The same cells without galactose, in which the message of this Ty is hardly made. And the Ty on the plasmid, which still had its intron at the end.

*Result.* With galactose the element moved much more often. In the new copies the intron was gone, cut out at the borders where splicing cuts [@boeke1985].

*Rules out.* That the element moves as DNA. There is no known way to take an intron out of DNA so exactly.

*Open.* Whether all elements with a reverse transcriptase move like this. Each kind needs its own test.
:::

::: definition def:g2-14-retrotransposon (Retrotransposon) {lean="none: a term of biology"}
A **retrotransposon** is a transposable element that is copied into RNA, copied back into DNA by a reverse transcriptase, and joined to a new place. The old copy stays where it was.
:::

Read the last sentence again. The old copy stays. That is the great difference to Ac. The cell can make many messages from one element, and each could become a new copy. "Copy and paste" is a figure of speech, but it says the right thing about numbers.

## The one that fills us

The most common element with its own reverse transcriptase in humans is LINE-1, or L1 for short. A whole one has about 6,000 base pairs and two genes. One makes a protein that holds RNA. The other makes a large protein with two tools in it: one cuts DNA, and one is a reverse transcriptase [@hancks2016]. Its way into the genome is different from that of a virus. The copy is made at the target itself, as @fig:g2-14-line-strip shows.

::: mechanism mech:g2-14-line-copy (How L1 copies itself into a new place)
1. *Message.* The cell reads the element, and its RNA goes out to the ribosomes. The two proteins are made there and bind to the RNA, often to the same one that they were made from. All of it goes back into the nucleus.
2. *Nick.* The large protein cuts one strand of the DNA, mostly between the T and the A of 5'-TTTTAA-3'. That sets free a 3' end with four T.
3. *Copy.* The A tail at the 3' end of the RNA pairs with these T. They are the primer, and the reverse transcriptase copies the RNA from its tail towards its front.
4. *Close.* The other strand is cut too, a second strand of DNA is made, and the gaps are closed. The letters between the two cuts stand on both sides now.

::: figure fig:g2-14-line-strip {fig=g2-14-line-strip width=1 alt="Four panels. 1, message: an element in the chromosome, an orange RNA with a tail of A, and two plum proteins on it. 2, nick: a double strand with 5'-TTAAAA-3' above and 3'-AATTTT-5' below; the lower strand is cut between the A and the first T. 3, copy: the A tail of the RNA is paired with the four T, and a new blue strand grows to the left along the RNA. 4, close: a new element with two strands in the chromosome, with a dashed part at its front end that is missing, and the same short stretch at both sides."}
L1 at work. The cut target serves as the primer. In the last panel the copy is shorter than the original, as most are.
:::
:::

Step 3 begins at the tail and often does not get to the front. More than 99 of 100 L1 copies in our genome lack a part of their front end [@hancks2016]. Such a copy has no promoter and only a part of its genes. It will never make another. It lies where it is and is copied with the chromosome, mutation by mutation less like what it was.

How do we know this? That the nick itself is the primer was shown in 1993 for a relative of L1 in the silk moth, in a tube with the pure protein, its RNA and a target [@luan1993]. And how do we know that a human L1 can move at all? John Moran, Haig Kazazian and co-workers put a human L1 into human cells in a dish, with a marker gene that works only after splicing and copying back. It was the intron trap again. New copies appeared. A change of one amino acid in the reverse transcriptase brought them down a hundred to a thousand times [@moran1996].

## One that travels on another's ticket

The most common element in our genome by number is a short one, called Alu. It has about 300 base pairs and no gene for any protein. Then how does it get copied? Marie Dewannieux, Cécile Esnault and Thierry Heidmann gave cells in a dish a marked Alu, and nothing happened. When they added an L1, the Alu moved [@dewannieux2003]. Its RNA is taken up by the large protein of L1.

You have met this before. Ds has no transposase and is moved by the one of Ac. Alu has no reverse transcriptase and is copied by the one of L1. Neither needs a plan. A sequence that fits an enzyme that is there gets handled by it.

::: compare cmp:g2-14-five-elements (Five kinds side by side)
| | Ac and Ds | Retrovirus | Ty | L1 | Alu |
| --- | --- | --- | --- | --- | --- |
| Travels as | DNA | RNA | RNA | RNA | RNA |
| Old copy | leaves | stays | stays | stays | stays |
| Enzyme that copies | none | reverse transcriptase | reverse transcriptase | reverse transcriptase | that of L1 |
| Leaves the cell | no | yes | no | no | no |
| Length in base pairs | 4,600 and less | 7,000 to 13,000 | 6,000 | 6,000, mostly less | 300 |
| Repeat of the target | 8 | 4 to 6 | 5 | mostly 4 to 20 | mostly 4 to 20 |
:::

The lengths and repeats of the table come from several papers [@pohlman1984; @ictvretroviridae; @serrao2015; @farabaugh1980; @hancks2016].

::: check chk:g2-14-trap-for-ac
What would the intron trap show if you used it on Ac?
:::

::: check chk:g2-14-tail-first
Why are L1 copies broken off at the front and not at the back?
:::

::: check chk:g2-14-relatives
A retrovirus enters a cell that will become an egg, and its provirus sits in a chromosome. Later a mutation destroys the gene for its outer envelope. What does it look like to a biologist a million years later?
:::
