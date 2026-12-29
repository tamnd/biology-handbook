---
title: The machine that splices
---

In the nucleus of a human cell there are short RNAs that are never translated. One of them, U1, has 164 nucleotides and sits in a small particle with proteins. For years nobody could say what it does. Then in 1980 two groups wrote its front end beside the borders of introns, one line above the other, and saw base pairs [@lerner1980; @rogerswall1980].

That was an idea on paper. How did it become knowledge?

## Pairs at the border

The front of U1 can pair with the border between an exon and its intron, the 5' splice site. @fig:g2-06-u1-pairing shows a site that fits at all nine places. Most real sites fit at some of them. The first intron of human beta-globin begins with GTTGGT and follows on CAG, and it fits at seven.

Two U's of U1 in this stretch are in a changed form, pseudouridine, which pairs with A as U does. The figure prints them as U.

::: figure fig:g2-06-u1-pairing {fig=g2-06-u1-pairing width=1 alt="Three small duplexes of RNA. Below is the message from 5' to 3', C A G and then G U A A G U; above is U1 RNA from 3' to 5', G U C C A U U C A. Panel a: all nine bases pair, and a dashed line marks the border of exon and intron behind the third. Panel b: the G at the fifth place of the intron is an A, and it stands apart from the C of U1. Panel c: that C of U1 is a U, and all nine bases pair again."}
(a) The front of U1 on a border of exon and intron. The two strands run in opposite directions. (b) A changed letter in the intron spoils one pair. (c) A matching change in U1 brings the pair back. The arrows mark the changed letters. The change is an example of ours.
:::

::: evidence ev:g2-06-u1-rescue (Do the letters pair, or do they only look as if they could?)
*Question.* A base change at the fifth place of an intron stops the splicing at this border. Is it because the pair with U1 is lost?

*Predictions.* If the pair matters, a U1 with the matching change will bring splicing back. If the intron needs this letter for another reason, a changed U1 will not help.

*Method.* Yuan Zhuang and Alan Weiner put into human cells a viral gene with a changed border, and with it a gene for U1 with the matching change [@zhuangweiner1986].

*Control.* The changed border with normal U1 only.

*Result.* At a border changed in its fifth letter, the changed U1 brought splicing back strongly. At another border, changed in its third letter, it helped only a little, though the pair was restored.

*Rules out.* That the likeness on paper is chance. The pair forms in the cell, and it matters.

*Open.* The second border shows that a good pair with U1 is needed and is not enough. Another RNA reads the same letters later on.
:::

The logic of this test is worth keeping. One change breaks a contact, a second change on the other side mends it. When two wrongs make a right, the two places touch.

## Five particles come and go

The whole machine is built anew on each intron. Its main parts are five particles, each with one short RNA, called U1, U2, U4, U5 and U6, and with its own proteins. More than 170 proteins have been found with the human machine at some moment, and about 110 at a time [@will2011].

::: definition def:g2-06-spliceosome (Spliceosome) {lean="none: a term of biology"}
A **spliceosome** is a large body of RNAs and proteins that forms on one intron, cuts it out, and comes apart again.
:::

A spliceosome forms, works and comes apart in this order.

1. **Find the borders.** U1 pairs with the 5' splice site. Proteins hold the end of the intron and the region of the branch.
2. **Lift the branch A.** U2 pairs with the letters around the branch. The A itself has no partner, bulges out of the short helix, and its 2' OH group is free to attack.
3. **Bring the rest.** U4, U5 and U6 join as one group. U6 is still bound to U4 and can do nothing.
4. **Change partners.** Proteins that use ATP pull RNA pairs apart. U1 leaves, and U6 takes its place at the 5' splice site. U4 leaves too. U6 now folds up with U2, and the active centre is there.
5. **Swap twice.** The branch A attacks, the machine shifts, and then exon 1 attacks. U5 holds the ends of the exons side by side.
6. **Come apart.** The joined exons leave, then the lariat. The particles are used again.

@fig:g2-06-spliceosome shows the moment in the middle of step 5.

Here is the answer about the energy. The two swaps run on the level, but the RNA pairs must be opened in the right order, and for this work ATP is used. The steps with ATP also serve as tests. A border that fits badly is more likely to fall off before the cut.

::: figure fig:g2-06-spliceosome {fig=g2-06-spliceosome width=1 alt="A wide cloud of pale grey dots, the proteins, a little under 30 nanometres across. Four coloured threads of RNA are folded in and out of it: U2 blue, U5 green, U6 orange and the precursor purple. They meet in the middle, where two small white circles mark the end of exon 1 and the base A of the branch. A bar shows 5 nanometres."}
A human spliceosome between the two steps, from its measured coordinates [@zhang2017splice]. Exon 1 has been cut off, and the lariat has formed. Each dot stands for five amino acids of a protein. Each thread runs along the phosphorus atoms of an RNA, and it is broken where the RNA moved too much to be seen. U1 and U4 have left.
:::

## Who does the chemistry?

The machine in the picture has 46 chains of protein and 4 of RNA. Is a protein the catalyst? The first hint against it came from a small organism in pond water, *Tetrahymena thermophila*.

Thomas Cech and co-workers studied an intron of 413 nucleotides in one of its ribosomal RNAs [@kruger1982]. The intron came out in the test tube without any extract. Perhaps a protein from the cells still stuck to the RNA? So they had the RNA made from a cloned gene by the polymerase of a bacterium. With magnesium ions and a guanosine it still cut out its own intron.

An RNA can be a catalyst. All enzymes known until then were proteins. The chemistry in *Tetrahymena* is made of two swaps too, but here a free guanosine makes the first attack, and no lariat forms.

And the spliceosome? Its active centre is held by U6. Two metal ions sit there, bound to phosphates of U6, and they help the oxygens to come and go. In 2013 Sebastian Fica and co-workers changed single oxygen atoms of these phosphates to sulfur. Splicing stopped. With another metal, one that binds sulfur well, it came back, and this worked for both steps [@fica2013]. The proteins build the frame and drive the changes. RNA does the cutting.

::: check chk:g2-06-u1-seven
Write the last three letters of exon 1 of beta-globin and the first six of its intron as RNA: CAGGUUGGU. Compare them with CAGGUAAGU, which fits U1 at each place. Which places fail to pair as G with C or A with U?
:::

::: check chk:g2-06-atp-gone
You take all ATP out of a splicing extract before you add the precursor. Do you expect free exon 1? Compare with the intron of *Tetrahymena*.
:::
