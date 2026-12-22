---
title: Packing and release
---

At the trans side of the Golgi apparatus insulin is nearly home, but it is not yet insulin. It is still proinsulin, and it must now be packed, cut and stored until the body calls for it. A beta cell does not drip insulin out all the time. It holds a large store and lets it go in a burst when the blood sugar rises. This section follows the last part of the road: the packing into grains, the final cut, and the release.

## Into a grain

At the trans side the proinsulin is packed into a **secretory granule**, a bag of membrane larger and denser than the little transport vesicles of the route. Inside the grain two enzymes cut the proinsulin: they remove the C part and leave the finished insulin, the A and B parts held by their disulfide bonds. The free C part, called C-peptide, stays in the grain and is released with the insulin, so a doctor can measure it to tell how much insulin a person's own cells have made.

Inside the grain the insulin does not stay loose. With the help of zinc and calcium, insulin molecules pack together into tight, regular crystals. This is why a grain has a dark, dense core in the electron microscope. Packing the hormone as a solid lets the cell store a great deal of it in a small space, ready for a fast release.

::: evidence ev:granule (How large is a grain, and how much insulin does it hold?)
*Question.* How wide is an insulin storage grain, and how many insulin molecules does one grain contain?

*Method.* Researchers froze beta cells of a mouse cell line and looked at single grains with two kinds of electron microscope. One kind gave the width of the whole grain. The other gave a sharp view of the crystal in the core, so that the spacing of the insulin molecules in the crystal could be read and the number in the core worked out.

*Control.* The spacing in the core matched the known crystal of zinc-insulin, so the dense core is a crystal of the hormone and not some other dense matter.

*Result.* A whole grain was about \qty{250}{nm} across, and the dense core about \qty{200}{nm} [@asai2022]. From the size of the core and the spacing of the crystal, one grain held about 60,000 insulin molecules. An older estimate, from the 1980s, gave about 200,000 for a human grain, so the exact count is still open; but the order of magnitude, tens to hundreds of thousands, is clear.

*Rules out.* It rules out the idea that insulin is stored loose in the grain. The core is a dense, regular crystal.

*Open.* The count comes from one mouse cell line, and it rests on a model of the crystal. A human beta-cell grain may hold a different number, and the older and newer estimates do not yet agree.
:::

::: example ex:how-many-grains (Grains for a meal)
A beta cell holds about 10,000 grains in store. Suppose it empties about \qty{1e7}{} insulin molecules after a meal, a round figure. If one grain holds about 60,000 molecules [@asai2022], the number of grains the cell empties is
$$ N = \frac{\qty{1e7}{}}{60000} \approx \qty{170}{}. $$
So a cell empties only on the order of a hundred grains for one meal, a small part of its store. A beta cell holds the store ready, which is why it can answer at once and does not have to make the insulin fresh each time. The store, built slowly over hours, is drawn on a little at a time.
:::

## Letting go: exocytosis

A full grain waits near the cell membrane. When the blood sugar rises, the beta cell takes in the sugar, burns it, and the signals from that burning cause the grains to move to the membrane and fuse with it. The grain membrane joins the cell membrane, and the contents, insulin and C-peptide, spill into the blood outside. The release of a grain's contents in this way, by fusion of its membrane with the cell membrane, is **exocytosis**.

The last step of fusion is run by proteins that pull the two membranes together, the [[snare-protein>]] proteins, guided to the right place by a [[rab-gtpase>]]. You meet both in Volume C6, where the machinery of vesicle traffic is the subject. Here the point is the pattern: the grain waits, and only a signal lets it go.

::: mechanism mech:insulin-journey (Insulin from ribosome to blood)
1. A ribosome makes proinsulin straight into the endoplasmic reticulum, led by its signal piece (@sec:a-protein-made-for-export).
2. Proinsulin folds and forms its three disulfide bonds, and the quality check holds it until it is folded (@sec:folding-and-the-quality-check).
3. A COPII vesicle carries proinsulin from the endoplasmic reticulum to the cis side of the Golgi apparatus (@sec:the-journey-and-the-clock).
4. Proinsulin passes through the Golgi stack and is packed, at the trans side, into a secretory granule.
5. Inside the granule, enzymes cut proinsulin into insulin and C-peptide, and the insulin packs into a dense crystal with zinc.
6. When blood sugar rises, the granule fuses with the cell membrane, and insulin and C-peptide spill into the blood.

::: figure fig:c1-08-insulin-journey {fig=c1-08-insulin-journey width=1 alt="A strip of six panels along a cell, from the nucleus to a blood vessel. One: a ribosome feeds a chain into the endoplasmic reticulum. Two: the chain folds with three cross-links. Three: a small bag carries it to a stack of sacs. Four: it leaves the stack packed in a larger grain. Five: inside the grain the chain is cut and the pieces pack into a dark core. Six: the grain fuses with the cell membrane and empties into the vessel."}
The whole route in six steps. The number of each panel is the number of the step. Follow one cargo dot from the first panel to the last. Not to scale.
:::
:::

## Two kinds of secretion

Insulin leaves by a store that waits for a signal. This is regulated secretion: the cell builds a store of grains and empties it only when called. But a cell also sends out some proteins all the time, with no store and no wait, such as the proteins that build the mesh around cells. This is constitutive secretion, a steady stream straight from the Golgi apparatus to the membrane. Both use the same early road. They part at the trans side of the Golgi apparatus, where regulated cargo is packed into waiting grains and constitutive cargo is sent straight out.

::: compare cmp:two-secretions (Two ways to send a protein out)
| | When it leaves | A store? | Example |
| --- | --- | --- | --- |
| Regulated secretion | Only at a signal, such as a rise in blood sugar | Yes, a store of grains waits near the membrane | Insulin from a beta cell |
| Constitutive secretion | All the time, as fast as it is made | No, a steady stream from the Golgi apparatus | Proteins of the mesh around cells |
:::

::: check chk:c1-08-store-use
A beta cell keeps a large store of insulin grains near its membrane. What can the cell do with such a store that a cell making insulin fresh for each meal could not?
:::

::: check chk:c1-08-dense-core
Why does packing insulin as a dense crystal, rather than keeping it loose in the grain, help a cell that must store a lot of the hormone and release it fast?
:::

::: check chk:c1-08-which-secretion
A protein is made and sent out at a steady rate, with no store and no wait for a signal. Is this regulated or constitutive secretion? Name one kind of protein that leaves a cell in this way.
:::
