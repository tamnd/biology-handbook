---
title: A hand that fits one shape
---

Hold up both arms so that your body makes a Y. You are now an antibody. Your two hands are alike, and each closes around one shape. Your legs have nothing to do with the grip. They are the end by which others can take hold of you.

An [[antibody>]] is a protein of this form. The blood of an animal is full of them, and Volume H1 tells what they do there. For us it is a tool. It weighs about 150 kDa, half as much again as protein X with its 102 kDa. @fig:f7-13-true-size draws them side by side.

::: figure fig:f7-13-true-size {fig=f7-13-true-size width=1 alt="To scale: an antibody as a Y with two arms, about 15 nanometres wide, beside protein X as a ball of 6 nanometres and Pgk1 as a ball of 5. On the right, X with a first antibody and a second antibody that sits on the first; the pile is several times as large as X."}
The tool is larger than the thing it finds. All molecules are drawn at one scale. The balls for X and Pgk1 have the least size that a protein of this mass can have [@erickson2009].
:::

So a picture with two antibodies on X shows mostly antibody.

## The patch, not the protein

The hand at the end of an arm is small. It cannot embrace a whole protein. It lies against a patch.

::: definition def:f7-13-epitope (Epitope) {lean="none: a term of laboratory practice"}
An **epitope** is the patch of a molecule that an antibody holds on to.
:::

How small is it? In 1986 A. G. Amit and co-workers published the first picture, atom by atom, of an antibody on a protein. The protein was lysozyme from the white of a hen's egg. On it, 16 residues are in contact with the antibody, and on the antibody 17 are in contact with lysozyme [@amit1986].

::: example ex:f7-13-small-patch (How much of a protein does the hand touch?)
Lysozyme has 129 residues, and 16 of them touch the antibody. That is $16/129 = 0.124$ of the chain, about one residue in eight.

Protein X has 908 residues. If a patch on it also has about 16, the hand touches $16/908 = 0.018$ of the chain, less than 2 percent. The rest could be anything, and the antibody would hold on as before.
:::

So an antibody does not know a protein. It knows a patch. Three things follow, and they explain most of the trouble in this chapter.

- *Another protein can have a similar patch.* Then the hand closes there too.
- *The patch can disappear.* When the chain is unfolded, a patch made of two loops that lay side by side is torn apart. The same antibody can then be blind on a blot and good on the folded protein, or the other way round.
- *The patch can be covered*, by a partner or by the chemical that keeps a slice of tissue firm.

## Tight on one, loose on many

A wrong protein does not have to fit well. It is enough that there is plenty of it.

::: example ex:f7-13-loose-grip (A loose grip on a crowd)
*Example with made-up numbers.* An antibody is added at $\qty{10}{nM}$. It holds X with a dissociation constant of $\qty{1}{nM}$ and another protein Z with $\qty{100}{nM}$, a hundred times looser. As in Volume M1, the occupied share is the concentration divided by the sum of the concentration and the constant:
$$ 10/(10 + 1) = 0.91, \quad 10/(10 + 100) = 0.09 $$
Per molecule, X gets ten times as much antibody as Z. This looks safe.

Now let the cell hold 1,000 molecules of X and 10,000 of Z. Then $1000 \times 0.91 = 910$ antibodies sit on X and $10000 \times 0.09 = 900$ on Z. The two signals are nearly equal, and half of what you see is not X.
:::

This is why the same bottle can be good in one tissue and bad in another. The hand has not changed. The crowd has. It is also why "the antibody binds X" and "what you see is X" are two different sentences.

*What is measured?* In all uses, how much antibody stays after washing. *What is assumed?* That it stays because of X.

## Where they come from

There are two old ways and a new one.

*From the blood of an animal.* When a foreign protein is put into a rabbit, its body makes antibodies against it. Some of the blood is taken, and it holds a mixture. There are hands for many patches of the protein, and all the other antibodies of this rabbit too. Such a mixture is called *polyclonal*. When the rabbit dies, the mixture is gone. The next rabbit makes another one, under the same label.

*From one line of cells, for ever.* Each cell that makes antibodies makes a single kind. But in a dish it soon dies. In Cambridge, Georges Köhler and César Milstein joined such cells from a mouse with cells of a mouse tumour that can divide without end [@kohler1975].

::: evidence ev:f7-13-fused-cells (Can one antibody be made without end?)
*Question.* Can a cell line in a dish go on making one antibody whose target was chosen before?

*Method.* A mouse had met red blood cells of a sheep. Köhler and Milstein fused cells of its spleen, which make antibodies, with tumour cells and let single fused cells grow into colonies.

*Control.* The target had been chosen beforehand, and the tumour cells had never met it. So a colony that acts on sheep cells must have got its antibody from the spleen.

*Result.* Some colonies made antibodies against the red cells of sheep, and went on making them [@kohler1975].

*Rules out.* That a cell loses its one kind of antibody when it becomes immortal.

*Open.* Whether the antibody holds on to anything else. The line repeats a good and a bad one with equal faith.
:::

::: definition def:f7-13-monoclonal (Monoclonal antibody) {lean="none: a term of laboratory practice"}
A **monoclonal antibody** is an antibody of which all molecules are alike, because all come from one line of cells or from one known gene.
:::

Milstein wrote later that he had been after something else, the question why there are so many kinds of antibodies. The cell line was a by-product, and it was not made for use [@milstein1999].

*From a gene.* The part of an antibody that grips can also be made with no animal at all. In 1990 John McCafferty and co-workers put it on the coat of a harmless virus that lives on bacteria. From a crowd of such viruses they fished one in a million by its target [@mccafferty1990]. The gene lies in the virus, so its letters can be read. An antibody whose letters are known can be made again in any year, and it is the same.

## The price that others pay

One honest sentence belongs here: the rabbit is injected and bled, and the mouse is killed for its spleen. Experts of the European Union estimate that about one million animals a year are used for antibodies in the EU, and they add that nobody can count it exactly [@ecvam2020]. In 2020 the science service of the EU recommended to stop, because antibodies without animals can do the same work in most uses. Far fewer of them are on sale, though. Volume F11 speaks about the [[three-rs>]], the rules for work with animals.

You can do something about this without a laboratory. A bad antibody costs an animal and gives nothing back. Each control that finds it early saves the next one.

::: check chk:f7-13-lost-patch
An antibody was made against folded protein X. It holds on to X in a drop of cell juice. On a blot, where all chains are unfolded, it shows nothing. A colleague says: "Then it never was an antibody against X." What do you answer?
:::

::: check chk:f7-13-new-rabbit
A paper of 2004 used "rabbit antibody against X". You buy "rabbit antibody against X" from the same company today. Why may you not expect the same picture? Which kind of antibody would have spared you this question?
:::
