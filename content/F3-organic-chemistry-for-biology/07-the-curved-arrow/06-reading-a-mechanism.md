---
title: Reading a mechanism
---

A mechanism is the step-by-step account of how a reaction happens: which bonds break and form, in what order, and through what, if anything, in between. Each step is a set of curved arrows. To read a mechanism is to read its arrows in order. This section reads two, a one-step mechanism and a two-step one, and names the short-lived particle that a two-step mechanism makes in the middle.

## A one-step mechanism

In a one-step mechanism everything happens at once. The bonds break and form together, in a single pass, with no stop along the way. The step drawn in @fig:f3-07-one-step is of this kind. A nucleophile attacks a carbon as the leaving group departs, both in the same motion. There is no moment at which the carbon is anything but on its way from start to product.

::: figure fig:f3-07-one-step {fig=f3-07-one-step width=1 alt="A one-step mechanism drawn in three frames. On the left, a nucleophile, a hydroxide O H minus with a lone pair, approaches a carbon joined to three hydrogens and to a leaving group X, from the side opposite the group. Two curved arrows are drawn at once: one from the oxygen lone pair to the carbon, one from the carbon-X bond to X. In the middle frame, a bracket shows the carbon part-bonded to both the incoming oxygen and the leaving X at the same time, marked with part bonds, labelled one pass, nothing stops here. On the right, the product: the carbon joined to the O H, with X minus gone. A note reads the two bonds change together in a single step."}
A one-step mechanism. The new bond forms as the old bond breaks, in one pass. The middle frame is not a particle that exists; it is the halfway picture of a single motion. This is the substitution of Chapter 8, read here only for its shape.
:::

## A two-step mechanism and its intermediate

In a two-step mechanism the reaction stops once in the middle. The first step makes a particle; the second step uses it up. That particle is real, though it lasts only a moment.

::: definition def:f3-07-reactive-intermediate (Reactive intermediate) {lean="none: a term of chemistry, not a statement of mathematics"}
A **reactive intermediate** is a particle that forms in one step of a mechanism and is used up in the next. It is a real species, not a halfway picture, but it lasts only a moment because it reacts on quickly. On an energy graph of the reaction it sits in a shallow dip between two barriers.
:::

The commonest reactive intermediates in this volume are two kinds of charged carbon, named here and used in Chapters 8, 9 and 12.

::: definition def:f3-07-carbocation (Carbocation) {lean="none: a term of chemistry, not a statement of mathematics"}
A **carbocation** is a carbon with only three bonds and a positive charge. It is short of electrons, so it is an electrophile and seeks a pair from a nucleophile. It is a reactive intermediate, met in the substitution of Chapter 8 and the addition of Chapter 9.
:::

::: definition def:f3-07-carbanion (Carbanion) {lean="none: a term of chemistry, not a statement of mathematics"}
A **carbanion** is a carbon with a lone pair and a negative charge. It is rich in electrons, so it is a nucleophile and brings its pair to an electrophile. It is a reactive intermediate, met in the carbon-to-carbon joins of Chapter 12.
:::

The two-step mechanism in @mech:f3-07-two-step runs through a carbocation. The first step breaks the carbon-to-leaving-group bond, and the leaving group takes the pair, which leaves the carbon with three bonds and a positive charge. That carbocation is the reactive intermediate. The second step lets a nucleophile bring a pair to the empty carbon, making the new bond. Read the two steps in order and the whole change is clear.

::: mechanism mech:f3-07-two-step (A two-step substitution through a carbocation)
1. The carbon-to-leaving-group bond breaks on its own. One curved arrow runs from that bond to the leaving group, which departs with the pair. The carbon is left with three bonds and a positive charge, a carbocation. This step is slow, because breaking the bond costs energy and nothing yet pays it back.
2. A nucleophile brings a pair to the carbocation. One curved arrow runs from a lone pair on the nucleophile to the positive carbon, making the new bond and giving the carbon its fourth bond again. This step is fast, because a carbocation is poor in electrons and grabs a pair readily.

::: figure fig:f3-07-two-step-strip {fig=f3-07-two-step-strip width=1 alt="Two panels. Panel 1: a carbon joined to three groups and to a leaving group X, with a curved arrow from the carbon-X bond to X; an arrow leads to a flat, three-bonded carbon carrying a plus charge, labelled carbocation, the reactive intermediate. Panel 2: a water molecule with a lone pair approaches the positive carbon, with a curved arrow from the oxygen lone pair to the carbon; an arrow leads to the carbon now joined to the oxygen. Below, a caption reads step 1 makes the carbocation and is slow; step 2 uses it up and is fast."}
The two steps of the mechanism. Step 1 breaks a bond and makes the carbocation, the reactive intermediate. Step 2 adds the nucleophile to the carbocation. Not to scale.
:::
:::

This shape, break first and add second, is how the enzyme lysozyme cuts the sugar chain of a bacterial wall: it runs the reaction through a carbon that is briefly short of electrons, held and steadied by the enzyme [@mcmurry2016]. The cell does not avoid reactive intermediates; it builds enzymes that hold them for the moment they live.

## Where the intermediate sits in energy

The difference between the two mechanisms shows on a graph of energy along the reaction, in @fig:f3-07-intermediate-energy. A one-step mechanism has a single hill, one [[activation-energy]] to climb from start to product. A two-step mechanism has two hills, and between them a dip. The reactive intermediate sits in that dip. It is lower than the peaks on either side, so it is a real resting place, but higher than the start and the product, so it does not last. This settles the second prediction from the opening: the short-lived particle sits in a dip between two peaks, not at a peak and not at the lowest point.

::: figure fig:f3-07-intermediate-energy {fig=f3-07-intermediate-energy width=0.95 alt="Two energy graphs side by side, each with the reaction progress on the horizontal axis and energy on the vertical axis. On the left, a one-step mechanism: a single smooth hill from the starting materials up to one peak and down to the products, the peak marked the barrier. On the right, a two-step mechanism: the curve rises to a first peak, falls into a dip, then rises to a second peak and falls to the products. The dip is marked the reactive intermediate, above the start and the product but below both peaks. The first peak is drawn higher than the second. A note reads the intermediate rests in the dip; it does not last because the peaks on each side are easy to cross."}
Energy along the reaction. A one-step mechanism crosses one barrier. A two-step mechanism crosses two, with a dip between them where the reactive intermediate rests. The intermediate is a real particle, lower than the peaks, but it lives only a moment because it is higher than the start and the product.
:::

::: example ex:f3-07-count-steps (How many steps, and what rests between?)
A mechanism is drawn as two sets of arrows, with a positively charged carbon shown between them. How many steps does it have, what is the charged carbon called, and where does it sit on an energy graph?

The mechanism has two steps, one set of arrows for each. The positively charged carbon is a carbocation, a reactive intermediate. On an energy graph it sits in the dip between the two peaks, above the start and the product but below both barriers.
:::

## See the arrows with your hands

You cannot see electrons move. You can build a safe paper model that follows them, so that the rules of this chapter become something you do, not only something you read.

::: lab lab:f3-07-paper-arrows (Push the electrons on paper) {kind=home kit=extras number=1 hazard=0 minutes=30 days=1 replicates=1 people=self organisms="" control="check each drawing against the four rules of @sec:rules-that-forbid-a-wrong-arrow"}
This observation uses only paper, a pencil and a handful of coins. Each coin stands for one pair of electrons. You will move the coins along the arrows you draw and check that the rules hold.

Draw the step. On a sheet of paper draw a hydroxide ion, $\mathrm{OH^-}$, with three lone pairs on its oxygen, near a carbon joined to three hydrogens and to a leaving group. Write the formal charge beside each atom that carries one.

Place the pairs. Put a coin on each lone pair and a coin on each bond. The coins are the pairs of electrons that could move.

Draw and walk the arrows. Draw the first curved arrow from a lone pair on the oxygen to the carbon, and slide that coin into the new carbon-oxygen bond. Draw the second arrow from the carbon-to-leaving-group bond onto the leaving group, and slide that coin onto the group as a new lone pair.

Check the rules. For each arrow, ask the four questions of @sec:rules-that-forbid-a-wrong-arrow: does the tail sit on a pair of electrons, does the head land on an atom or a bonding gap, does any atom pass four bonds, and does the total charge match on both sides. Add the charges before and after; they should give the same total.

Repeat for the proton transfer of @fig:f3-07-formal-charge and for the two steps of @mech:f3-07-two-step. Each time, move the coins and run the four checks. You are now doing, by hand, the bookkeeping that every mechanism in the next chapters needs.

::: safety
This activity uses only paper, a pencil and coins, and has no chemical hazard. It is a modelling exercise, not a chemistry experiment. Do not bring any cleaning products, solvents or acids into it, and never mix cleaning products with each other, because some mixtures give off poisonous gases. Wash your hands after handling coins.
:::
:::

::: check chk:f3-07-one-vs-two
What is the difference between a one-step and a two-step mechanism, in terms of what happens in the middle?
:::

::: check chk:f3-07-intermediate-energy
A reactive intermediate lasts only a moment. Where does it sit on an energy graph of the reaction, and why does this explain its short life?
:::

::: check chk:f3-07-predict-two
Return to your second prediction from the opening. Where does the short-lived particle of a two-step mechanism sit on an energy graph?
:::
