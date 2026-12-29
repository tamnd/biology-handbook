---
title: What side chains can do
---

In 1965 a protein from the white of a hen's egg became the first enzyme with a known structure: lysozyme [@blake1965]. Across one face of the molecule runs a cleft, long enough to hold a piece of a sugar chain. From then on people could put a finger on the side chains in such a cleft and ask what each of them was doing there.

The side chains themselves are not special at all. The histidine of an active site is the same as in a hundred other places. What is special is the place: its neighbours, the angle at which it stands, and the substrate beside it.

## Four jobs

A substrate is the molecule that an enzyme works on. @fig:m1-12-four-jobs shows four things that a side chain can do to it.

*Hold it.* A hydroxyl or an amide group makes [[hydrogen-bond|hydrogen bonds]]. An oily side chain gives an oily part of the substrate a place away from water, as in the [[hydrophobic-effect|hydrophobic effect]]. Holding brings two molecules together, and it also lines up the bond that is to break.

*Move a proton.* A group that leaves often needs a proton to go as a stable molecule. A nucleophile often has to lose one before its electron pair is free. A side chain that can take a proton and give it back clears both obstacles.

*Bring an electron pair.* Some side chains carry an oxygen or a sulfur with a lone pair and can act as a [[nucleophile]] themselves. For a moment the substrate is then joined to the enzyme by a [[covalent-bond|covalent bond]].

*Steady a charge.* Halfway through a reaction a charge often appears where none was before. A group of opposite charge beside it, or an N-H that points at it, lowers the energy of that stage.

::: figure fig:m1-12-four-jobs {fig=m1-12-four-jobs width=1 alt="Four panels, each with a side chain at the plum edge of an enzyme and a piece of substrate in blue. Panel a, hold: the ring of phenylalanine lies between oily side chains. Panel b, move a proton: a histidine ring takes a proton from an O-H, with a curved arrow from the lone pair of its nitrogen. Panel c, bring a pair: the oxygen of a serine points with a curved arrow at a carbonyl carbon. Panel d, steady a charge: two N-H groups point at an oxygen with a minus sign."}
Four jobs of a side chain, drawn with chymotrypsin in mind. The enzyme is plum, the substrate blue. Red arrows start at an electron pair and end where the pair goes. The blue rounds in (a) are oily side chains. In (d) the two N-H groups belong to the backbone of the enzyme. Not to scale.
:::

Two of these jobs have names that you will meet in every book on enzymes.

::: definition def:m1-12-acid-base (Acid-base catalysis) {lean="none: a term of chemistry, not a statement of mathematics"}
**Acid-base catalysis** by an enzyme is the speeding up of a reaction by a group that gives a proton to the reacting molecules or takes one from them. At the end of the round this group is back in its first form.
:::

::: definition def:m1-12-covalent (Covalent catalysis) {lean="none: a term of chemistry, not a statement of mathematics"}
**Covalent catalysis** is the speeding up of a reaction by a path on which a part of the substrate is joined to the enzyme by a covalent bond for a time. A later step cuts this bond, so the enzyme is free again at the end.
:::

The last sentence of both definitions matters. A side chain that gives its proton away and never gets it back has reacted once and is spent. In a catalyst every change is undone before the round is over.

## Who can move a proton?

A proton mover must be half willing. If a group holds its proton too tightly it never gives one away, and if it holds it too loosely it never takes one back. Its pKa tells you which kind it is. Recall from F2: at a pH equal to the pKa, half of the groups have the proton. One unit of pH above, about one in eleven still has it.

In a folded protein the pKa of a side chain varies with its place. A survey of 541 measured values in 78 proteins gives these means and spreads [@grimsley2009].

| Side chain | Mean pKa in proteins | Spread (standard deviation) | Mostly at pH 7 |
| --- | --- | --- | --- |
| aspartic acid | 3.5 | 1.2 | $\mathrm{COO^-}$ |
| glutamic acid | 4.2 | 0.9 | $\mathrm{COO^-}$ |
| histidine | 6.6 | 1.0 | both forms |
| cysteine | 6.8 | 2.7 | both forms |
| tyrosine | 10.3 | 1.2 | $\mathrm{OH}$ |
| lysine | 10.5 | 1.1 | $\mathrm{NH_3^+}$ |

Histidine stands out. Near the pH of a cell a good share of its rings are ready to take a proton, and the others have one to give.

::: example ex:m1-12-histidine-share (How many histidines are ready to take a proton?)
Take a histidine with a pKa of 6.6 at pH 7.4. The Henderson-Hasselbalch equation of F2 says that the ratio of the form without the proton to the form with it is ten to the power pH minus pKa.

$$\frac{[\mathrm{His}]}{[\mathrm{HisH^+}]} = 10^{7.4 - 6.6} = 10^{0.8} \approx 6.3$$

So out of 7.3 parts, 6.3 parts have no proton: $6.3/7.3 \approx 0.86$. About 86 of 100 such histidines can take a proton at once, and 14 of 100 have one to give.
:::

The spread in the table is as important as the mean. A glutamic acid in an oily corner holds its proton more tightly, because a charge is badly off with no water around it. A group next to a positive ion lets go more easily. So the fold tunes the tools.

## Four ways to question an active site

How can anyone know what a side chain does in a reaction that takes a thousandth of a second? No single experiment shows it. Ask of each claim which of these four kinds of evidence stands behind it.

::: compare cmp:m1-12-evidence (What each kind of evidence can and cannot say)
| | What you do | What it shows | What it leaves open |
| --- | --- | --- | --- |
| *Time it* | measure the product from the first instant | how many steps there are, and which is slow | which atoms take part |
| *Look at it* | find the places of the atoms in a crystal | who stands beside whom, to a hundredth of a nanometre | whether the crystal shows the working state |
| *Trap it* | stop the reaction halfway and catch the molecule | that an intermediate exists | whether it is on the normal path |
| *Change it* | swap one side chain for another | how much the reaction loses without it | what the side chain did before, step by step |
:::

A mechanism is believed when several of the four agree, and doubted as soon as one says no.

::: check chk:m1-12-which-tool
You want a side chain that gives a proton at pH 7 to a group that leaves. Lysine has one to give, and so has a histidine with its proton on. Which one parts with it more easily, and how can you tell from the table?
:::
