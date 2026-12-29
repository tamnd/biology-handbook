---
title: Thiamine takes the pair
---

Cut a loaf of bread and look at the holes. Each was a bubble of carbon dioxide, and nearly each molecule of that gas was cut from a small acid with three carbons, pyruvate. It comes out of the breakdown of sugar. An enzyme of yeast takes its acid end off as carbon dioxide and leaves acetaldehyde, which then becomes alcohol.

$$\mathrm{CH_3COCOO^- + H^+ \rightarrow CH_3CHO + CO_2}$$

## Where can the pair go?

Follow the electrons. The bond between the acid end and the next carbon is a shared pair. When carbon dioxide leaves, it leaves without this pair, since its carbon has all it needs in its bonds to oxygen. So the pair stays behind on the other carbon, and that carbon becomes a [[carbanion]].

F3 told you that a carbanion can live next to a carbonyl group, because the oxygen can take the pair up: that is an [[enolate]]. But here the pair stands *on* the carbon of the carbonyl group, not beside it. The oxygen cannot help. There is no place to go, and so pyruvate in water keeps its acid end for a long time.

What would help is a group on this carbon with a hole for a pair. No side chain has one that would do. Thiamine diphosphate has. It is vitamin B1 with two phosphates on its tail. In its middle sits a ring of five atoms with a sulfur and a nitrogen in it, and the nitrogen has four bonds and a positive charge. The carbon between the two, carbon 2, is the place where all happens. @fig:m1-13-thiamine-steps shows it in each of the six steps.

## Once around

::: mechanism mech:m1-13-thiamine (Thiamine diphosphate takes carbon dioxide off pyruvate)
1. *The ring gets ready.* Carbon 2 of the ring loses its proton and keeps the electron pair. It is a carbanion that stands next to a positive nitrogen, and that makes it cheap enough.
2. *It attacks.* The pair on carbon 2 goes to the middle carbon of pyruvate, the one with the double bond to oxygen. A pair of that double bond moves up onto the oxygen, which takes a proton.
3. *Carbon dioxide leaves.* The bond to the acid end breaks. Its pair moves between the two carbons, and a pair of the ring moves onto the nitrogen. The nitrogen is neutral for a moment.
4. *The pair comes back.* The nitrogen pushes its pair back into the ring, and the carbon that has lost its carbon dioxide takes a proton.
5. *The product lets go.* The OH group loses its proton. Its oxygen makes a double bond to carbon, and the pair of the bond to the ring goes back to carbon 2.
6. *Free again.* Acetaldehyde leaves. The ring stands as it stood in step 1, with its pair on carbon 2, ready for the next pyruvate.

::: figure fig:m1-13-thiamine-steps {fig=m1-13-thiamine-steps width=1 alt="Six panels in two rows. Each shows a ring of five atoms with a sulfur S and a nitrogen N, dark. One: carbon 2 of the ring has an electron pair; the nitrogen is positive. Two: pyruvate, blue, has come to carbon 2; a red arrow goes from the pair to its middle carbon, and a second one lifts a pair of the double bond onto the oxygen. Three: the two are joined; a red arrow starts at the bond to the acid end and a second one ends at the nitrogen; carbon dioxide leaves. Four: the nitrogen is neutral with a lone pair, and there is a double bond between ring and carbon; red arrows lead the lone pair into the ring and a pair of the double bond to a proton. Five: the carbon has a hydrogen and an OH group; one red arrow leads the pair of the bond back to the ring, another makes a double bond to oxygen. Six: acetaldehyde has left and the ring has its pair again."}
One round of thiamine diphosphate in pyruvate decarboxylase. Only the five-sided ring of the coenzyme is drawn, dark; R and R′ are the rest of it. Pyruvate and its pieces are blue. Red arrows show where an electron pair goes, and each starts at a pair or at a bond. Not to scale.
:::
:::

Look at the nitrogen in the six panels of @fig:m1-13-thiamine-steps. It is positive in all but the fourth. That is the whole trick. For the length of one step the ring stores the pair that carbon dioxide left behind, and then gives it back. In F3 [[pyridoxal-phosphate|pyridoxal phosphate]] did the same for amino acids, with another ring. Chemists call such a place an electron sink.

Notice also that the coenzyme never leaves. It is joined to the substrate by a bond in steps 3 to 5 and free in step 6, all inside one pocket. $\mathrm{NAD^+}$ is put right by a second enzyme. Thiamine diphosphate puts itself right.

## How do we know that it is carbon 2?

For twenty years after the coenzyme was found, nobody could say which corner of it does the work.

::: evidence ev:m1-13-breslow (Which hydrogen of thiamine comes off?)
*Question.* Thiamine has many hydrogens. Is one of them loose enough to leave a carbanion behind?

*Method.* Ronald Breslow dissolved molecules with the ring of thiamine in heavy water, $\mathrm{D_2O}$, at room temperature and added no base. A hydrogen that comes off is replaced by a deuterium from the water, and the spectrum of the molecule shows it [@breslow1958].

*Control.* The comparison is inside the molecule. Each kind of hydrogen has its own place in the spectrum, so one tube puts them all to the same test.

*Result.* The hydrogen on carbon 2 of the five-sided ring changed places with deuterium, and it did so without any base.

*Rules out.* That carbon 2 cannot make a carbanion in water without a strong base. It does so all the time, if only for a moment.

*Open.* What the enzyme adds. Thiamine by itself does split pyruvate, but slowly.
:::

The enzyme adds much. In the same water at pH 6.2, pyruvate decarboxylase of yeast works about a million million times faster than thiamine without the protein [@huhta1992]. So the coenzyme brings the chemistry and the protein brings the speed. A part of that speed is known. In the enzyme another piece of the same coenzyme, an amino group on its second ring, lies beside carbon 2 and takes the proton. A glutamate of the protein switches this amino group on. The exchange that Breslow saw then runs faster by several powers of ten [@kern1997].

The tail with its two phosphates has a duty of its own. In the crystal of the yeast enzyme a magnesium ion ties the phosphates to the protein [@arjunan1996]. So this enzyme needs two helpers: a coenzyme that does the chemistry, and a metal that holds the coenzyme.

::: example ex:m1-13-chain-of-cause (What goes wrong first when thiamine runs out?)
Build a chain of causes. Four enzymes and groups of enzymes in your body use thiamine diphosphate. One of them, pyruvate dehydrogenase, takes the pyruvate from sugar and sends it on to be burned [@ott2020].

*Link 1.* No thiamine in the food. There is no new coenzyme.

*Link 2.* More and more pyruvate dehydrogenase stands without its coenzyme. An apoenzyme does nothing.

*Link 3.* Sugar is still broken down to pyruvate, but less of it goes on. So pyruvate piles up, and less fuel is burned.

*Link 4.* The cells that live mostly on sugar feel it first. Nerve cells do.

*The test.* The chain predicts too much pyruvate in the blood, and that it falls when thiamine is given. If pyruvate stayed normal, link 3 would be wrong.
:::

::: check chk:m1-13-sink
Suppose the nitrogen in the ring were a carbon with no charge. Which step would become hopeless, and why?
:::

::: check chk:m1-13-count-the-protons
How many protons does the round take up, and how many does it give off? Compare your count with the equation at the top of this section.
:::
