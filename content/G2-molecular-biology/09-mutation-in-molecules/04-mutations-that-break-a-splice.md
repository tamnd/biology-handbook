---
title: Mutations that break a splice
---

Here is a puzzle from the clinic. A person has beta-thalassaemia. All 147 codons of the person's beta-globin genes are normal, from ATG to the stop. One letter differs, and it lies in intron 1, a stretch that the cell cuts out and throws away. How can a letter in the waste harm the protein?

The change is at place 143, from G to A. This is the first base of the intron. Recall from Chapter 6, RNA processing, how the splicing machine finds an intron. Nearly each intron begins with GT, written GU in the RNA, and ends with AG. A few letters around them count too. In mammals the best start of an intron reads CAG|GTAAGT, where the line is the cut [@roca2008]. Without the GT the machine finds no start.

::: definition def:g2-09-splice-site-mutation (Splice site mutation) {lean="none: a term of genetics, not a mathematical statement"}
A **splice site mutation** is a change in the letters at the start or the end of an intron that weakens or destroys the site at which the message is cut and joined.
:::

There is a second way to spoil a splice. A change can lie at some distance from both ends and *make* a site, or make a weak one stronger. @fig:g2-09-splice-strip has both ways.

::: mechanism mech:g2-09-four-splices (Three ways to lose a splice)
1. In the normal message (panel a), exon 1 is joined to exon 2, and the 130 bases of intron 1 are gone.
2. A change of the first base of the intron (panel b) destroys the normal start. The machine now uses hidden places that look a little like a start: two in exon 1 and one in the intron.
3. A change near the end of the intron (panel c) makes a new AG with the right letters before it. Most messages are joined there, and they keep 19 bases of the intron.
4. A change in exon 1 (panel d) makes a hidden start stronger. A part of the messages is cut there and loses the last 16 bases of the exon.

::: figure fig:g2-09-splice-strip {fig=g2-09-splice-strip width=1 alt="Four panels, each with exon 1, intron 1 and the start of exon 2 to one scale. Panel a, normal: one arc joins the end of exon 1 to the start of exon 2. Panel b, the first base of the intron is changed: a cross on the site, and three dashed arcs start at hidden places, two in exon 1 and one in the intron. Panel c, a new end in the intron: a thick arc marked 90% lands at the new AG, 19 bases before the exon, and a thin arc marked 10% lands at the exon. Panel d, a hidden start in exon 1: one arc starts 16 bases before the end of exon 1, the other at the end."}
Intron 1 of beta-globin and three changes that spoil it. Each arc is a join: what lies under it is cut out. Boxes are exons, and the pale part of exon 1 lies before the start codon. In panel (c) the white box is a piece of intron that stays in the message.
:::
:::

## The dead site

The change at place 143 is c.92+1G>A. Richard Treisman, Stuart Orkin and Tom Maniatis put this gene into mammalian cells in culture and looked at the RNA that the cells made [@treisman1983]. No message was cut at the normal place. Three hidden places were used in its stead. They lie 38 and 16 bases before the end of exon 1, and 13 bases into the intron [@roca2003]. Each of the three has a GT at the cut.

Two other changes, at bases 5 and 6 of the same intron, did not kill the site. They made it weaker, and the same three hidden places took a part of the messages. So the first two letters are a must, and those behind them change the share.

None of the three hidden joins gives a good message. A cut 38 bases early, 16 bases early or 13 bases late never moves the frame by a multiple of three. The frame behind the join is wrong each time.

## A new end in the intron

The next case was found in 1981. A gene from a person with beta-thalassaemia had one change only, in the middle of an intron. Neither end was touched [@spritz1981]. The change is at place 252, base 110 of the intron, where a G has become an A. The letters there now read TTAG in place of TTGG. An intron ends with AG.

::: evidence ev:g2-09-ivs-one-ten (Ninety wrong messages in a hundred)
*Question.* Does this one letter in the intron cause the disease, and by which way [@busslinger1981]?

*Method.* Meinrad Busslinger, Nicholas Moschonas and Richard Flavell put the changed gene into HeLa cells, a line of human cells that make no beta-globin of their own. Then they mapped where the RNA was cut and joined.

*Control.* The normal gene went into the same kind of cells in the same way. Its message was joined at the right places. So the cells and the method do not cause wrong joins.

*Result.* About 90 percent of the messages of the changed gene were joined at the new AG and kept a piece of the intron. About 10 percent were normal.

*Rules out.* The gene is copied, and the message leaves the nucleus. The fault is in the splicing, and one letter is enough for it.

*Open.* HeLa cells are no red blood cells. The share in a person need not be exactly 90 percent, and why the machine prefers the first AG was not answered by this experiment.
:::

Calculate what the wrong message says. It keeps 19 bases, TCTATTTTCCCACCCTTAG, and 19 is not a multiple of three. The frame shifts at once. The letters from the end of exon 1 on read AGT CTA TTT TCC CAC CCT TAG: six amino acids and a stop. The chain has 36 amino acids with the first methionine, and no use. The other tenth of the messages gives good chains, so the person makes a little beta-globin.

## When silent is not silent

Now to the third prediction. Codon 25 is GGT, for glycine. In one gene it has become GGA. Glycine again: by the definition of @sec:silent-missense-nonsense this mutation is silent. Yet this gene came from a person with beta-thalassaemia, and no other change was found in it [@goldsmith1983].

Look at the letters as a splicing machine meets them. The hidden start 16 bases before the end of exon 1 lies here. It reads GTG|GTGAGG. Compare it with the best start:

| Place | Letters, 5' to 3' | Letters that agree with CAG\|GTAAGT |
| --- | --- | --- |
| normal start of intron 1 | CAG\|GTTGGT | 7 of 9 |
| hidden start in exon 1 | GTG\|GTGAGG | 5 of 9 |
| the same, with c.75T>A | GAG\|GTGAGG | 6 of 9 |
| the same, with c.79G>A | GTG\|GTAAGG | 6 of 9 |

The change of codon 25 brings the hidden start one letter nearer to the best one. In monkey kidney cells with this gene, a part of the messages was cut at the hidden start, and the amount of normal message fell by 75 percent. To count letters is a rough tool, for not all nine letters weigh the same. It points in the right direction here.

The last row of the table is an old friend: haemoglobin E. Its change, c.79G>A, puts lysine in place of glutamate [@huntingram1959e], and it is common in South East Asia [@fucharoen2012]. It lies in the same hidden start, four letters further on. Orkin and co-workers showed in 1982 that HeLa cells with this gene remove intron 1 slowly and cut some messages at the hidden start [@orkin1982]. So this one letter does two things at once. It changes an amino acid, and it lowers the amount of the message.

::: pitfall pit:g2-09-silent-is-a-word-about-codons (Silent is a word about codons)
A letter in an exon belongs to a codon, and it can also belong to a signal for splicing. The word "silent" looks only at the codon. Before you call a change harmless, ask what else is written at its place.
:::

Most silent changes do no harm that anyone has found. The beta-globin gene of many people differs from the record in codon 3, with CAC in place of CAT, and @sec:reading-a-variant-with-care comes back to it.

::: check chk:g2-09-nineteen
Why does it matter that the piece of intron that stays has 19 bases? What would change if it had 18, with no stop in them?
:::

::: check chk:g2-09-control-hela
In the experiment of Busslinger and co-workers, what would you conclude if the normal gene too had given 90 percent wrong messages in HeLa cells?
:::
