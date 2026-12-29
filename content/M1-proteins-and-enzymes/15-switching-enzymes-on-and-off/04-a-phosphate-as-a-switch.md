---
title: A phosphate as a switch
---

You hear a crash behind you and you run. In the first second your leg muscles need fuel, and they have a store of it: glycogen, a branched chain of glucose units. An enzyme called glycogen phosphorylase cuts glucose units off the ends. In a muscle at rest most of this enzyme is switched off, or the store would burn away while you sit. After one second of hard work most of it is switched on [@katz2022].

## Two forms of one enzyme

Carl and Gerty Cori had found phosphorylase in two forms, called *b* and *a* [@katz2022]. The *b* form works when the cell is short of energy and AMP piles up. The *a* form works without this signal. Edmond Fischer and Edwin Krebs found the difference by a detour through a piece of filter paper.

::: evidence ev:m1-15-filter-paper (What turns phosphorylase *b* into *a*?)
*Question.* In a fresh extract of muscle, phosphorylase was found in the *b* form. After the usual cleaning it was in the *a* form. What had changed it?

*Method.* Fischer and Krebs went through the steps of the cleaning one by one. The change came after the extract had run through filter paper [@fischer1955; @bertolotti2018].

*Control.* The same extract through filter paper that had been washed first. No *a* form appeared.

*Result.* The ashes of burned paper, added to the washed run, brought the change back. So something in the paper that does not burn was needed. It turned out to be metal ions. Later experiments showed that ATP was needed too, and an enzyme from the muscle itself.

*Rules out.* That the paper held something harmful back. If so, washed paper would have worked as well.

*Open.* What ATP gave to the protein. It was one phosphate group, on one serine of each chain.
:::

The enzyme that Fischer and Krebs had found takes the last phosphate from ATP and puts it on another protein. The metal ion is its helper, as in Chapter 13, Helpers.

::: definition def:m1-15-phosphorylation (Protein phosphorylation) {lean="none: a name of a chemical change of a protein"}
**Protein phosphorylation** is the joining of a phosphate group to a side chain of a protein, most often to the oxygen of serine, threonine or tyrosine. An enzyme that does this with ATP is a **protein kinase**. An enzyme that takes the phosphate off with water is a **protein phosphatase**.
:::

## On, held, and off again

@fig:m1-15-phosphate-cycle follows one round.

::: mechanism mech:m1-15-phosphate-cycle (One round of the phosphate switch)
1. *Meet.* The kinase holds ATP in a cleft and the tail of phosphorylase beside it. The tail has a serine, number 14 of the chain.
2. *Hand over.* The oxygen of the serine attacks the last phosphorus of ATP. The phosphate changes places, and ADP leaves.
3. *Hold.* The phosphate carries negative charge, mostly two charges at the pH of a cell. Two arginines with positive charge hold it, one from the same chain and one from the partner chain. The tail folds down in a new place, and the enzyme goes over to its active shape.
4. *Take off.* A phosphatase brings water to the phosphorus. The bond is cut, phosphate drifts away, and the tail comes loose again.

::: figure fig:m1-15-phosphate-cycle {fig=m1-15-phosphate-cycle width=1 alt="Four panels. One: a kinase, drawn as an orange shape, holds ATP with three discs marked P, and beside it a plum enzyme with a loose tail that ends in OH. Two: the last disc P sits on the tail, and ADP with two discs leaves. Three: the tail lies on the plum enzyme, and the disc P is held between two plus signs. Four: a second enzyme brings water, the disc P leaves, and the tail is loose again."}
A phosphate goes on, is held, and comes off. The discs marked P are phosphate groups. The plus signs are the two arginines. Not to scale.
:::
:::

The two directions are two different reactions with two different enzymes. Both run downhill, and one round uses up one ATP. This is the price of a switch that can be set either way at any time.

The hold in step 3 has been seen. In crystals of the *b* form the first 18 amino acids are not located: the tail has no fixed place. In crystals of the *a* form the chain is seen from amino acid 10 on [@acharya1991; @barford1991]. The phosphorus of the phosphate lies \qty{0.38}{nm} from a nitrogen of arginine 69 in its own chain and \qty{0.36}{nm} from one of arginine 43 in the partner chain. We measured these from entry 1GPA. @fig:m1-15-phosphorylase-tail shows where the tail lies: where the two chains meet. Held there, it turns the two chains a little against each other, and this changes the active sites far away [@sprang1988; @johnson1994].

::: figure fig:m1-15-phosphorylase-tail {fig=m1-15-phosphorylase-tail width=1 alt="Two outlines of a pair of large chains at one scale, one chain plum and the other pale plum. In a, form b, no tail is drawn. In b, form a, a thick orange line lies on each chain near the middle, where the chains meet, with a disc marked P on it. A bar marks two nanometres."}
Glycogen phosphorylase, a pair of chains, drawn from the coordinates. (a) The *b* form, entry 1GPB [@acharya1991]. The first 18 amino acids have no fixed place and are not in the entry. (b) The *a* form, entry 1GPA [@barford1991]. The tail (orange) lies where the chains meet, and a phosphate (P) holds it there.
:::

::: check chk:m1-15-why-charge
A changed phosphorylase has alanine in place of serine 14. What can the kinase no longer do, and which form will this enzyme stay in?
:::

## How fast can the switch be?

Mouse muscle gives the numbers. At rest about 10 % of the phosphorylase of a fast muscle is in the *a* form. After one second of strong stimulation it is about 70 %. If the work goes on, the share falls again after 10 to 20 seconds [@katz2022].

::: example ex:m1-15-kinase-ratio (How much must the kinase gain?)
Let the kinase add phosphate at $k_1$ per second to each *b*, and the phosphatase take it off at $k_2$ per second from each *a*. In a steady state as many molecules go each way. So $k_1 \times b = k_2 \times a$, and

$$\frac{a}{b} = \frac{k_1}{k_2}$$

In words: the ratio of the forms is the ratio of the two speeds.

At rest $a/b = 0.1/0.9 = 0.11$. In work $a/b = 0.7/0.3 = 2.33$. The ratio of the speeds must grow $2.33/0.11 = 21$ times.

We assumed a steady state. After one second this may not be reached, so the true change may be larger.
:::

What makes the kinase faster? Calcium ions, the same signal that makes the muscle pull. A second path comes through adrenaline from the blood: it switches on another kinase, which switches on this one [@nelson2021]. One kinase molecule acts on many targets, so each step makes the signal larger. You met this [[signal-amplification>|signal amplification]] in C1, Chapter 12.

The phosphate is not the only control. In work AMP rises, and it switches on the *b* form from a second place. Mice that lack the kinase cannot make the *a* form, and yet their working muscles break down glycogen [@katz2022]. So the enzyme answers to its own cell through second places, and to nerve and blood through a phosphate.

## A phosphate does not mean "on"

The same muscle has an enzyme that builds glycogen. When it gets phosphate, it slows down [@katz2022]. To build and to break down at the same time would waste ATP. But it also shows that a phosphate has no meaning of its own. What it does depends on the protein, and on the place where it sits.

The human genome has 518 genes for protein kinases [@manning2002] and about 189 for phosphatases [@bertolotti2018]. A survey of 33 lines of human cells counted more than 200,000 places with a phosphate [@koenig2026]. For most of them it is open what the phosphate does, if it does anything.

::: check chk:m1-15-half-on
In a steady state the kinase and the phosphatase of an enzyme have the same speed for each molecule. What share of the enzyme has a phosphate? What share is it if the kinase becomes four times faster?
:::
