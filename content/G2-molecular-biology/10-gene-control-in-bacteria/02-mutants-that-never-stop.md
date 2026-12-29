---
title: Mutants that never stop
---

Take a normal *E. coli* and feed it with anything but lactose. It makes hardly any LacZ. Now and then a mutant turns up that makes LacZ all the time, with lactose or without. Geneticists call such a mutant *constitutive*.

François Jacob and Jacques Monod collected many of them in the 1950s. The mould of the last section cannot explain them. They have no lactose, and their enzyme is there, and it works.

## Three proteins that move together

The mutants had a second lesson. Besides LacZ and LacY there is a third protein, LacA, whose use to the cell is less clear. In a constitutive mutant all three come without lactose. One change had touched three proteins at the same time [@ullmann2011].

The genes lie side by side on the DNA in the order *lacZ*, *lacY*, *lacA*. In front of them lies one [[promoter]], the place where [[rna-polymerase|RNA polymerase]] sits down and begins to read (Chapter 5, Transcription). The polymerase copies all three genes into one long [[messenger-rna|messenger RNA]], and we say *message* for short. If it starts, the cell gets three proteins. If it does not start, the cell gets none.

::: definition def:g2-10-operon (Operon) {lean="none: a term of genetics"}
An **operon** is a group of neighbouring genes that are read from one promoter into one message, together with the stretch of DNA that controls the reading.
:::

Jacob, Monod and two co-workers made the word in 1960 [@jacob1960]. An operon is a way to keep tools together. Who eats lactose needs the carrier and the enzyme, and one without the other is waste.

## Something is lost

The changes in most constitutive mutants lie in a fourth gene, *lacI*, next to the three. LacI has no part in eating lactose. What does it do?

A healthy *lacI* gene may *stop* the three genes, and a broken one cannot stop them any more. Or a broken *lacI* gene makes something new that *starts* them. Arthur Pardee, Jacob and Monod found a way to tell the two apart. They used the mating of bacteria, in which one cell slowly threads its DNA into another.

::: evidence ev:g2-10-genes-enter-a-cell (The genes walk into a cell that never had them)
*Question.* Does a healthy *lacI* gene make a substance that stops the *lac* genes?

*Method.* Donor cells had healthy genes *lacZ* and *lacI*. The receiving cells had both genes broken. No lactose was there, and nothing like it. During the mating the healthy genes passed into the receiving cells, and the authors measured LacZ from minute to minute [@pardee1959; @ullmann2011].

*Control.* Without lactose neither parent makes LacZ by itself: the donor because its genes are shut, the receiver because its *lacZ* is broken.

*Result.* The enzyme appeared within a few minutes after *lacZ* had come in. After an hour or so its making stopped. When the authors then added an inducer, it began again.

*Rules out.* That the healthy *lacZ* gene needs lactose to be read. In a cell that had never held a working LacI it was read at once. The stop came later, as if a substance had to build up first.

*Open.* The experiment does not say what the substance is. The authors first thought of RNA.
:::

So the healthy *lacI* gene makes a brake. The brake needs time to build up, it fills the whole cell, and lactose takes it off. This is control by *stopping*. The genes are ready to be read, and what the cell must do is to let go.

::: definition def:g2-10-repressor (Repressor) {lean="none: a term of molecular biology"}
A **repressor** is a protein that binds to a certain place on the DNA and keeps RNA polymerase from reading the genes beside it.
:::

## Nine molecules in a cell

For years the repressor was an idea and not a thing. Walter Gilbert and Benno Müller-Hill caught it in 1966. They used a small molecule called IPTG. It lifts the brake as lactose does, but LacZ cannot cut it, so it stays. They made it radioactive.

They put juice of broken cells into a small bag. The wall of the bag had pores that let IPTG through and held proteins back. Outside swam radioactive IPTG. After some time there was more of it inside than outside. So something large in the bag held IPTG. Juice from mutants without a working *lacI* held none [@gilbert1966].

The thing was a protein. Four chains of 360 amino acids join to one repressor. A careful comparison of models and measurements gives $8.8 \pm 0.8$ repressors of four chains in a normal cell [@garcia2011].

::: example ex:g2-10-find-the-spot (Nine repressors look for one place)
The DNA of *E. coli* K-12 has about 4,600,000 base pairs, and nearly each of them can be the start of a place where a repressor may sit. One place is right.

*How much better must the hold be?* Let nine repressors share all places. If the right place held them no better than any other, it would be full for a share of $9/4600000 = 0.00000196$ of the time, two seconds in a million. To be full half of the time, it must hold $4600000/9 = 511000$ times better.

*What follows.* A repressor holds any DNA a little. It must hold one stretch, which @sec:two-copies-tell-what-can-travel shows, enormously better.
:::

## What takes the brake off

The small molecule that lifts the brake has a name too.

::: definition def:g2-10-inducer (Inducer) {lean="none: a term of molecular biology"}
An **inducer** is a small molecule that binds to a repressor and makes it let go of the DNA, so that the genes are read.
:::

In a cell that meets lactose, the inducer is not lactose. It is *allolactose*, a sugar with the same two halves joined at another place. LacZ itself makes it from lactose, beside its main work of cutting [@wheatley2013]. So a cell needs a few molecules of LacZ and LacY *before* it can notice lactose. It has them, since no brake holds without a gap. IPTG is the inducer of the laboratory.

The repressor is an [[allosteric-protein>|allosteric protein]]. The pocket for the inducer lies far from the part that holds the DNA. When it fills, the shape of the whole protein shifts a little, and the parts that held the DNA no longer fit. Volume M1 showed the same with enzymes: a signal at one place, an effect at another.

::: check chk:g2-10-stop-or-start
Suppose that the healthy *lacI* gene made an activator, a protein that *starts* the reading. What would a cell with a destroyed *lacI* gene do with lactose, and what without?
:::

::: check chk:g2-10-first-molecule
A mutant has a *lacZ* gene that makes no protein at all. Lactose is there, and the permease works. Will this cell make much *lac* message? And if you give IPTG?
:::
