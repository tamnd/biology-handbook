---
title: Growth only at the 3' end
---

St Louis, in the middle of the 1950s. In a small tube is the juice of broken *E. coli*, with a pinch of magnesium salt and a little DNA. A drop of a radioactive building block goes in. After half an hour the tube gets acid. Long DNA falls out as a white cloud, and loose building blocks stay in the water. A counter clicks at the white cloud, faintly at first. So some of the loose blocks have become part of long DNA, outside any living cell.

Arthur Kornberg and co-workers spent years on the enzyme behind these clicks. They purified it and named it for what it does.

::: definition def:g2-03-dna-polymerase (DNA polymerase) {lean="none: an enzyme named by its reaction"}
A **DNA polymerase** is an enzyme that adds nucleotides to the 3' end of a strand of DNA. Each new nucleotide is the partner of the next letter on a template strand.
:::

## What the tube must contain

::: evidence ev:g2-03-four-letters (Does the enzyme copy, or does it only join?)
*Question.* Does the enzyme string building blocks together in any order, or does it need DNA to read from?

*Method.* Robert Lehman, Maurice Bessman, Ernest Simms and Arthur Kornberg mixed the purified enzyme with building blocks, one of them radioactive. They measured how much of the label went into long DNA [@lehman1958; @bessman1958].

*Control.* The same tube with one thing left out each time: no DNA, no magnesium, no enzyme, or three kinds of building block in the place of four.

*Result.* Only the full mixture gave a strong signal. The DNA had to be there. All four building blocks had to be there, each with three phosphates [@alberts2023].

*Rules out.* An enzyme that joins whatever is at hand.

*Open.* It did not show that this enzyme is the one that copies the chromosome in the cell. It is not, as @sec:short-pieces-on-one-strand tells.
:::

The building blocks are deoxynucleoside triphosphates: a base, a sugar and three phosphate groups in a row. The four are written dATP, dGTP, dCTP and dTTP. The phosphate next to the sugar is called alpha, the next beta, and the last gamma.

## One letter goes on

The end of a growing strand carries a free OH group at the 3' carbon of its last sugar. This is the end where the next letter goes on. The step is a [[one-step-substitution|substitution]] at phosphorus, and you know its parts from Volume F3: the oxygen of the OH is the [[nucleophile]], and two phosphates together are the [[leaving-group]]. @fig:g2-03-add-a-unit shows the step before and after.

Four things happen, one after the other:

1. **Fit.** A triphosphate drifts into the enzyme and lies down opposite the next letter of the template. Most arrivals do not fit, and they drift away again. If the pair is right, the enzyme closes round it.
2. **Attack.** The oxygen of the 3' OH group attacks the alpha phosphorus. Two magnesium ions hold the groups in place. They also draw charge away from the oxygens, which makes the attack easier.
3. **Leave.** The bond between the alpha and the beta phosphate breaks. The beta and the gamma phosphate leave together, as pyrophosphate.
4. **Move on.** The new letter is now joined to the strand by a [[phosphodiester-bond]]. It brings its own free 3' OH group. The enzyme opens, slides one letter along the template, and waits for the next.

::: figure fig:g2-03-add-a-unit {fig=g2-03-add-a-unit width=1 alt="Before: the last sugar of the growing strand has a free OH at its 3 prime carbon. Beside it is a nucleotide with three phosphates, alpha, beta and gamma. One curved arrow goes from the oxygen of the OH to the alpha phosphorus, a second from the bond between alpha and beta to the oxygen between them. After: one phosphate joins the two sugars, pyrophosphate has left, and the new nucleotide carries a free 3 prime OH."}
One nucleotide goes on. The template is left out, and so are the hydrogens on the carbons. The red oxygen is the one that attacks.
:::

Follow the red oxygen. It belongs to the old end, and it stays in the bridge between the two sugars.

Where does the push come from? The incoming block pays for its own bond. Three phosphates side by side, all with negative charges, repel each other, and breaking the row lets go of energy. Another enzyme then cuts the pyrophosphate into two single phosphates with water. The reaction back would need pyrophosphate, and there is hardly any left.

::: example ex:g2-03-write-the-copy (Write what the enzyme writes)
A template reads 3'-TACGGATCA-5'. The strand that grows on it has reached 5'-ATGC. Which building blocks go on next, and in which order?

The strand has four letters, opposite T, A, C and G. The next letters of the template are G, A, T, C, A. Their partners are C, T, A, G, T.

So the enzyme takes dCTP, dTTP, dATP, dGTP and dTTP. The strand becomes 5'-ATGCCTAGT-3'. Each step sets one pyrophosphate free, five in all.

Look at the directions. The new strand grows from 5' to 3', and the template is read from 3' to 5'.
:::

## A hand that holds the end

In 1998 Ying Li, Sergey Korolev and Gabriel Waksman caught a polymerase in the act, or nearly so [@li1998]. The enzyme comes from *Thermus aquaticus*, a bacterium of hot springs. @fig:g2-03-polymerase-hand shows it from the places of its atoms. It looks like a half-closed right hand. The double helix lies in the palm, the thumb leans over it, and the fingers close on the new building block.

::: figure fig:g2-03-polymerase-hand {fig=g2-03-polymerase-hand width=1 alt="The chain of a DNA polymerase as a tangled line with the shape of a half-closed right hand. Between the thumb on one side and the fingers on the other lies a short double helix. The end of the primer strand and the triphosphate, in the accent colour, meet at the palm, where two magnesium ions sit."}
A DNA polymerase with template, growing strand and triphosphate, drawn from the entry 3KTQ of the Protein Data Bank. The chain of the protein is purple. The pale part at the bottom does not take part in the step.
:::

How do you photograph a step that takes a thousandth of a second? The three took away one atom. The last sugar of the growing strand had an H in the place of the 3' OH group. The triphosphate came, the fingers closed, the metal ions sat down, and nothing more happened. There was no oxygen to attack. So the crystal shows the enzyme waiting, with every part in its place. The 3' OH group is no detail of the drawing. It is the place where the strand grows.

::: principle prin:g2-03-three-prime (Growth at the 3' end) {scope="The DNA and RNA polymerases that copy genes and genomes, in cells and in viruses. Ligase joins whole strands and is another matter." evidence=ev:g2-03-pulse-and-direction lean="none: a statement about enzymes, found by experiment"}
A strand of DNA or RNA grows at its 3' end only. The new strand is written from 5' to 3', and the template is read from 3' to 5'.
:::

The evidence that this holds in the living cell comes in @sec:short-pieces-on-one-strand.

## Why not at the other end?

Growth at the 5' end is not forbidden by chemistry. One can draw it. Then the *strand* would carry the three phosphates on its last letter, and the incoming block would bring the OH. Why does no enzyme that copies a genome work like this?

Think of a mistake. Now and then a wrong letter goes on. Many DNA polymerases have a second active site that cuts the last letter off again, and then the strand goes on growing. After the cut a normal 3' end is there, with its OH, and the next block brings its three phosphates along. Now try it with the other plan. The three phosphates went on with the wrong letter, and they leave with it. The end that remains has none, and the strand is stuck. A strand that grows at its 3' end can be corrected, and it pays nothing extra for it. This is an argument and not a measurement. Volume G9 tells how often each kind of correction happens.

::: check chk:g2-03-label-which-phosphate
You want a new strand to become radioactive, and you can buy dATP with ³²P in the alpha, the beta or the gamma phosphate. Which one do you need, and what happens with the other two?
:::

::: check chk:g2-03-no-oxygen
A small share of the dCTP in a tube has no OH at its 3' carbon. What happens to a strand that takes such a block, and what do you see when you sort all strands of the tube by length?
:::
