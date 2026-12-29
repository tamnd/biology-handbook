---
title: An adaptor that Crick expected
---

Raney nickel is a grey powder. Chemists keep it under water, because it can catch fire when it dries in air. It does one thing well: it pulls sulfur out of organic molecules and puts hydrogen in its place. In 1962 six people shook this powder for half an hour with a small RNA that had an amino acid on its end. Then they asked a ribosome what it thought of the result. This section is about the answer.

## Two alphabets that do not touch

A [[codon]] is three bases in a row. An [[amino-acid]] has a side chain. How does the one find the other?

The first guess of many people was a mould. Perhaps the bases of the message form twenty kinds of hollow, and each side chain drops into its own. Francis Crick did not believe it. A row of bases offers places for [[hydrogen-bond|hydrogen bonds]], all along its edge. What hollow of bases could hold isoleucine and refuse valine, when the two differ by one $\mathrm{CH_2}$ group?

So Crick turned the question round. If the amino acid does not fit the codon, something must stand between them. He proposed an *adaptor*: a small molecule that carries an amino acid at one place and meets the codon at another. It would meet the codon with three bases of its own, so it would hold some RNA. There would be at least twenty adaptors, and twenty enzymes, each joining one amino acid to its adaptor [@crick1958].

You use such a thing when you travel and the plug of your lamp does not fit the wall. You change neither the lamp nor the wall. You put a small piece between them that fits both.

Crick had thought this up from an armchair. In Boston, Mahlon Hoagland, Paul Zamecnik and co-workers found the thing in a tube. They gave radioactive amino acids to an extract of rat liver. Before the label came into protein, it sat on a small RNA in the clear part of the extract, held by a covalent bond [@hoagland1958]. Today it is called transfer RNA, and the next section looks at its shape.

## Who is read, the adaptor or its load?

Think of the ribosome at the moment when transfer RNA with cysteine arrives at the codon UGU. Two things could be tested there.

- *The load is read.* The ribosome, or the codon, feels the side chain of cysteine.
- *The adaptor is read.* Only the RNA counts. The ribosome takes whatever hangs on it.

In a normal cell you cannot tell. Cysteine always hangs on the RNA for cysteine, so both ideas predict the same protein. You need an adaptor with a wrong load. And here the powder helps. The side chain of cysteine is $\mathrm{CH_2SH}$. Take the sulfur away, and it is $\mathrm{CH_3}$. That is the side chain of alanine. The rest of the molecule does not change, and it still hangs on the RNA for cysteine (@fig:g2-08-alanine-swap).

::: figure fig:g2-08-alanine-swap {fig=g2-08-alanine-swap width=1 alt="Above, three drawings in a row. A transfer RNA for cysteine carries cysteine with an SH group. Nickel takes the sulfur away. The same transfer RNA now carries alanine with a CH3 group, and it pairs with the codon UGU. Below, pairs of bars show counts in new protein without and with a message of U and G. Cysteine on its own RNA: 162 and 508. Alanine on its own RNA: 158 and 169. Alanine on the RNA for cysteine: 67 and 527."}
The swap of 1962 and its result. The bars are the counts of Table 2 of the paper [@chapeville1962]. The third pair behaves like the first and not like the second.
:::

Now the two ideas part. The message was made of U and G in random order. It holds UGU, a codon for cysteine. It holds no codon for alanine, for they all begin with GC. If the load is read, alanine on the wrong RNA should find no place. If the adaptor is read, it should go in as cysteine does.

::: evidence ev:g2-08-alanine-swap (Does the ribosome read the amino acid or its RNA?)
*Question.* When an amino acid on a transfer RNA reaches the ribosome, does its own side chain help to choose the place?

*Method.* François Chapeville, Fritz Lipmann, Günter von Ehrenstein, Bernard Weisblum, William Ray and Seymour Benzer loaded transfer RNA of *E. coli* with radioactive cysteine. They shook it with Raney nickel, which turned a part of the cysteine into alanine. They gave it to an extract of *E. coli* with ribosomes and with a message of U and G, and counted the label in the new protein [@chapeville1962].

*Control.* Perhaps the nickel spoils the RNA so that it goes in anywhere. So they treated RNA with phenylalanine in the same way and tested it with a message of U. It worked as well as before: 782 counts, against 775 without nickel. And without a message it gave no more than before, 111 against 108. A second control was alanine on its own RNA. The message of U and G did not call for it: 169 counts with the message, 158 without.

*Result.* The treated RNA answered to the message, 527 counts against 67. Then they took the new protein apart. The RNA that went in had 65 parts of label as alanine for each 35 as cysteine. In the protein there were 67 for each 33.

*Rules out.* That the ribosome or the codon tests the side chain. A ribosome that did so would have taken the cysteine and left the alanine.

*Open.* The chain was made on an artificial message in an extract. Did the same hold for a real protein?
:::

::: example ex:g2-08-label-in-protein (Does the ribosome prefer cysteine a little?)
The treated RNA held 3,500 counts as cysteine and 6,500 as alanine. In the protein the paper found 990 counts of cysteine and 2,020 of alanine. Did the ribosome make a choice?

The share of alanine before: $6500/(3500+6500) = 0.650$.

The share of alanine after: $2020/(990+2020) = 0.671$.

The two shares differ by 2 parts in a hundred, and alanine has the larger one. There is no sign that the ribosome held the wrong load back.
:::

The open question was settled within a year. Von Ehrenstein, Weisblum and Benzer gave the swapped RNA to an extract that made real haemoglobin of the rabbit. Alanine turned up in a piece of the chain where cysteine belongs [@ehrenstein1963].

::: principle prin:g2-08-adaptor (The adaptor is read) {scope="The usual twenty amino acids on ribosomes of all kinds of cell. How well an unusual amino acid goes in depends on its shape as well." evidence=ev:g2-08-alanine-swap lean="none: a statement about molecules, found by experiment"}
The ribosome places an amino acid by the three bases of the RNA that carries it. It does not test whether the amino acid on that RNA is the right one.
:::

Stay with this for a moment, for it has a cost. If a wrong amino acid is once on the RNA, nothing later puts it right. So the genetic code is not kept in the ribosome. It is kept where the RNA gets its load. Whoever does the loading must know both alphabets.

::: check chk:g2-08-valine-on-phe
A chemist puts valine on the transfer RNA for phenylalanine and gives it to an extract with a message made of U. What chain comes out? What chain comes out if the ribosome reads the load?
:::
