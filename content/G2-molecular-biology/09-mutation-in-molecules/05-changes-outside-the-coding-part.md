---
title: Changes outside the coding part
---

Around 1984 Stylianos Antonarakis and co-workers collected 22 chromosomes of Black Americans that carry a gene for beta-thalassaemia. The most common type stood on 9 of the 22. They read its beta-globin gene. Each codon was right, each splice site was right. One letter was different, 29 bases *before* the first letter of the message [@antonarakis1984]. No message ever contains this letter. It is never copied into RNA at all. What can it do?

## A weak promoter

The place is part of the promoter. Recall from Chapter 5, Transcription, that proteins sit down on the DNA before a gene and bring the RNA polymerase to its start. One of the signals is the TATA box. In beta-globin it reads CATAAAA and lies at places -32 to -26. At place -29 the fourth letter, A, has become G: CATGAAA.

::: evidence ev:g2-09-weak-promoter (A quarter of the message)
*Question.* Does the change at place -29 lower the amount of the message, or is it a harmless neighbour of some fault that nobody has seen yet [@antonarakis1984]?

*Method.* The gene was put into cells in culture, and the beta-globin RNA that it gave was measured. The RNA was measured in the blood-forming cells of people with the gene as well.

*Control.* The normal beta-globin gene was tested in the same way.

*Result.* In both tests the changed gene gave about 25 percent of the normal amount of RNA.

*Rules out.* A fault in the chain, in splicing or far away from the gene cannot be the main cause, because the cloned gene with this one difference shows the same loss in foreign cells.

*Open.* The numbers say how much message there is. They do not show which protein binds less well.
:::

A quarter of the message gives fewer chains, and each of them is normal. The thalassaemia of people with this change is mild. A second change, at place -87 in another signal of the promoter, also lowers transcription [@treisman1983]. So a promoter works more like a dimmer than like a switch. A letter in it changes *how much*, and never *which* amino acid.

## A message without its end

The other end of the gene has a signal too. In Chapter 6 you met the letters AATAAA, after which the message is cut and gets its tail. In one gene the signal reads AACAAA, a change at place 1584. The cell passes by the weak signal and cuts at the next AATAAA. The RNA that comes out is about 900 bases too long [@orkin1985]. The coding part in it is perfect, and still there is too little normal message, and the person has thalassaemia.

@fig:g2-09-gene-map puts all sixteen changes of our data set under the gene.

::: figure fig:g2-09-gene-map {fig=g2-09-gene-map width=1 alt="The beta-globin gene at the top, with three exons and a gap in intron 2. Below it seven rows with short bars at the places of the changes and the numbers of the places at the right. Promoter: -29. Silent: 59 and 125. Missense: 69, 70 and 129. Stop: 102, 298 and 1394. Lost bases: 70, 72, 75 and 306. Splice: 143 and 252. Tail signal: 1584."}
Sixteen changes of the beta-globin gene, sorted by class. Each bar stands at the place of its change. Bars that are close together look like one thick bar. The middle of intron 2 is left out. Data: Ensembl release 116 [@ensembl2026] and the papers named in this chapter.
:::

The sixteen are a choice for teaching, and most of them cause a disease. The gene also has 980 bases of intron, and most changes there have no effect that anyone has found.

## The place of a stop

The row "stop" of the figure has three changes. The first two lie in exons 1 and 2, the third in exon 3.

George Hall and Swee Lay Thein asked in 1994 how much message such genes give in people [@hall1994]. They took young red blood cells of people with one normal and one changed gene. So each person was their own control: both genes work in the same cells. With a stop in exon 2 there was almost no message from the changed gene. With a stop in exon 3 there was as much of it as of the normal one.

Why should a message vanish because of a stop? The cell checks its messages while they are read. The splicing machine leaves a few proteins on the message, about 20 to 24 bases before each join [@lehir2001]. A ribosome that reads as far as the normal stop pushes all of them off, because the normal stop lies behind the last join. If the ribosome stops early, some of these proteins stay on. They mark the message, and it is broken down [@kurosaki2019]. A stop in the last exon has no join behind it, so nothing marks it, and the message stays. The full name of this process is nonsense-mediated decay.

::: example ex:g2-09-stop-and-join (Which stops does the cell notice?)
*The rule.* In many genes a stop is noticed when it lies more than about 50 bases before the last join [@richards2015]. Beta-globin has its last join between exon 2 and exon 3.

*A stop at codon 40.* It begins at place 298, and exon 2 ends at place 495. The distance is $495 - 298 = 197$ bases. This is more than 50, so little message is expected. It was found so.

*A stop at codon 122.* It begins at place 1394, in exon 3. No join lies behind it. The message is expected to stay. This was found too.
:::

Now comes a surprise. The people with a stop in exon 2 and one normal gene were well. Those with a stop in exon 3 and one normal gene had a clear thalassaemia [@hall1994]. The later stop makes the longer chain, and the longer chain does more harm. A probable reason is that a cell full of such messages makes a great many broken chains, which clump. For other changes in exon 3 that give long and unstable chains, such clumps were seen in the cells [@thein1990]. No chain can be better than a bad chain, as long as the other gene is good.

So one stop is recessive and the other is nearly dominant, in the same gene. Volume G1 has these words. Here you see two molecular reasons behind them.

::: check chk:g2-09-dimmer
A person has the change at -29 in one gene and a normal second gene. Which share of the normal amount of beta-globin message do you expect, if each gene gives half of it in a person with two normal genes? What did you assume?
:::

::: check chk:g2-09-frameshift-and-decay
The loss of CTTT at codons 42 and 43 gives a stop at codon 60. Do you expect much of this message in the cells? Codon 60 begins at place $180 + 178 = 358$ of the normal gene.
:::
