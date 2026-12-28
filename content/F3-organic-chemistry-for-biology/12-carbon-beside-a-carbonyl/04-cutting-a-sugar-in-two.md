---
title: Cutting a sugar in two
---

Every cell that burns glucose for energy begins by cutting it in half. The pathway is glycolysis, and partway down it the six-carbon sugar is split into two three-carbon pieces [@nelson2021]. The cut is not made on the ring of glucose. First the cell adds a phosphate to each end and rearranges the sugar into fructose-1,6-bisphosphate, a six-carbon chain with a ketone in the middle. Then one enzyme, aldolase, breaks the chain cleanly between carbon three and carbon four. The two halves, each a three-carbon sugar, go on down the pathway. This section shows that the cut is the aldol reaction of Section 03, run backward.

## The aldol reaction in reverse

The aldol reaction joined two carbons and left an $\mathrm{-OH}$ on the beta carbon, two out from the carbonyl. Run every arrow of Section 03 the other way, and that same bond comes apart.

::: definition def:f3-12-retro-aldol (The retro-aldol reaction) {lean="none: a term of chemistry, not a statement of mathematics"}
The **retro-aldol reaction** is the aldol reaction run backward. It cuts the carbon-to-carbon bond between the alpha carbon and the beta carbon of a beta-hydroxy carbonyl compound. The $\mathrm{-OH}$ on the beta carbon becomes a new carbonyl, and the fragment that keeps the old carbonyl leaves as an enol or [[enolate]]. One molecule becomes two, each carrying a carbonyl group. A cell uses it to cut a large sugar into smaller ones.
:::

For the cut to run, the molecule needs the aldol pattern: a carbonyl, an alpha carbon, and an $\mathrm{-OH}$ on the beta carbon. Fructose-1,6-bisphosphate has it. Its ketone sits on carbon two, so carbon three is the alpha carbon and carbon four is the beta carbon. Carbon four carries an $\mathrm{-OH}$. That is the aldol pattern, and the bond that breaks is the one between carbon three and carbon four. @mech:f3-12-retro-aldol runs the cut, and @fig:f3-12-retro-aldol-sugar draws it in five panels, the strip the plan of this volume names for this step.

::: mechanism mech:f3-12-retro-aldol (Aldolase cuts fructose-1,6-bisphosphate)
1. The enzyme holds fructose-1,6-bisphosphate with its ketone on carbon two and the $\mathrm{-OH}$ on carbon four. A base on the enzyme takes the proton off that carbon-four $\mathrm{-OH}$, so the oxygen becomes an alkoxide.
2. The alkoxide pushes its pair down to make a new carbon-to-oxygen double bond on carbon four. As it does, the bond between carbon three and carbon four breaks, and that pair of electrons leaves with the top half of the chain.
3. The chain is now in two pieces. The bottom half, carbons four to six, is glyceraldehyde-3-phosphate, an aldehyde. The top half, carbons one to three, carries the pair on carbon three next to the carbonyl on carbon two, so it is an enolate.
4. The enolate takes a proton on carbon three from the enzyme. It becomes the keto form, dihydroxyacetone phosphate, a ketone.
5. The one six-carbon sugar is now two three-carbon sugars, dihydroxyacetone phosphate and glyceraldehyde-3-phosphate, each with its own carbonyl group. Both go on down glycolysis.

::: figure fig:f3-12-retro-aldol-sugar {fig=f3-12-retro-aldol-sugar width=1 panels=5 alt="Five panels, three above and two below, with the steps lettered, following the cut of fructose-1,6-bisphosphate. Panel one: the open six-carbon chain stood upright, a phosphate on carbon one at the top, a ketone carbonyl on carbon two, carbon three marked as the alpha carbon, an O H on carbon four marked in the accent colour as the beta carbon, and a phosphate on carbon six at the bottom; a base drawn as B takes the carbon-four O H proton, with two curved arrows. Panel two: the carbon-four oxygen now an alkoxide with a negative charge, and three curved arrows, one from the oxygen lone pair down to make a new carbon-to-oxygen double bond, one from the breaking bond between carbon three and carbon four to the bond between carbon two and carbon three, and one from the ketone double bond onto its oxygen. Panel three: the chain split into two pieces, the bottom piece drawn as glyceraldehyde-3-phosphate with an aldehyde on carbon four, and the top piece drawn as an enolate, with a double bond between carbon two and carbon three and the negative charge on the carbon-two oxygen. Panel four: a proton landing on carbon three of the top piece, with two curved arrows, turning the enolate into a ketone. Panel five: the two products side by side, dihydroxyacetone phosphate on the left and glyceraldehyde-3-phosphate on the right, each labelled and each with its carbonyl marked. A note reads one six-carbon sugar becomes two three-carbon sugars, the aldol reaction run backward."}
The retro-aldol cut of fructose-1,6-bisphosphate by aldolase, in five panels. The base takes the beta hydroxyl proton. The oxygen pushes down to a new carbonyl as the carbon three to carbon four bond breaks. The top half leaves as an enolate and then takes a proton to become dihydroxyacetone phosphate. The bottom half is glyceraldehyde-3-phosphate. One sugar becomes two.
:::
:::

In our own cells, aldolase does one more thing to make the cut easier. Before the bond breaks, a nitrogen of the enzyme adds to the carbon-two ketone and water leaves, making an [[imine>|imine]], a carbon-to-nitrogen double bond in place of the carbonyl. An imine pulls electrons even harder than a carbonyl, so it is a better place to park the pair during the cut. Chapter 13 draws the imine and this trick in full. The plain retro-aldol above is the heart of the step; the imine is the cell's way to run it faster.

::: principle prin:f3-12-retro-aldol (The aldol reaction and its reverse join and cut carbon skeletons) {scope="aldehydes and ketones with an alpha hydrogen and a beta hydroxyl, in the flask with an acid or a base and in cells with aldolase enzymes" evidence=ev:f3-12-two-trioses}
A carbon beside a carbonyl can be made a nucleophile, through its enol or enolate, and added to a second carbonyl to make a new carbon-to-carbon bond. The same step, run backward, cuts that bond. So one pair of arrows both builds a carbon skeleton and takes it apart. Exceptions: a carbonyl with no alpha hydrogen cannot make an enolate and cannot be the donor, and a molecule with no beta hydroxyl cannot run the retro-aldol.
:::

::: evidence ev:f3-12-two-trioses (Does aldolase cut the sugar into two three-carbon pieces?)
*Question.* When aldolase acts on the six-carbon fructose-1,6-bisphosphate, does it cut the chain into two three-carbon sugars, or into pieces of other sizes?

*Method.* Purified fructose-1,6-bisphosphate was held with purified aldolase, and the products were measured as they formed [@nelson2021].

*Control.* The same sugar held without the enzyme did not split at any useful rate, which shows the enzyme makes the cut.

*Result.* The enzyme gave dihydroxyacetone phosphate and glyceraldehyde-3-phosphate, two three-carbon sugars, in equal amounts [@nelson2021]. Run the other way, the enzyme joined the two trioses back into the six-carbon sugar.

*Rules out.* Equal three-carbon pieces rule out a cut into a two-carbon and a four-carbon piece, or a cut that needs no enzyme.

*Open.* The exact order of the proton moves inside the active site is harder to see and is still studied.
:::

## When the cut fails

::: case case:f3-12-fructose (A sugar that cannot be cut)
Some people are born without a working copy of the liver form of aldolase, the enzyme that cuts the fructose sugar. When they eat fruit or table sugar, the fructose is turned into its phosphate but cannot be cut, so the sugar phosphate builds up in the liver and traps the cell's phosphate [@nelson2021]. The person feels ill after sweet food, and learns to avoid it. The chemistry is the retro-aldol of this section: with the enzyme missing, the carbon-to-carbon bond is not cut, and the pieces pile up behind the block. This story explains a condition. It is not medical advice.
:::

## Taste the sugar break

You cannot cut a sugar phosphate at home, but you can watch sugar break into smaller molecules with heat, which runs through the same enols and the same carbon-to-carbon cuts.

::: lab lab:f3-12-caramel (Watch sugar turn to caramel) {kind=home kit=kitchen number=1 hazard=1 adult=true minutes=20 days=1 replicates=1 people=self organisms="" control="a spoon of the same sugar left unheated beside the pan, as the comparison"}
This observation uses only table sugar and a little heat. An adult does all the heating, because melted sugar is scalding hot and sticks to skin. Put a thin, even layer of white sugar in a clean pan. Keep a spoon of the same sugar unheated beside the pan as the comparison.

Watch, do not taste the hot sugar. An adult heats the pan gently. The sugar melts to a clear liquid, then turns pale gold, then dark brown, and gives off a sweet, nutty smell. The unheated sugar beside the pan stays white and has little smell. Let the caramel cool fully and harden before anyone touches it.

Explain it with the enols and the cut. Heat pushes the sugar into its enol forms and then breaks it, by carbon-to-carbon cuts like the retro-aldol of this section, into many small molecules. Those small molecules are the colour and the smell of caramel. The white sugar in the spoon has not been heated, so it has not enolised or broken, and it stays white and almost without smell. The colour and the smell are carbon-to-carbon bonds being made and cut, the chemistry of this chapter, driven by heat instead of an enzyme.

::: safety
Melted sugar is scalding hot, well above boiling water, and sticks to skin, so only an adult heats it and no one touches it until it is cold and hard. Keep the heat gentle and never leave the pan. Do not add any household chemical, cleaning product or bleach to the pan, and never mix cleaning products with each other, because some mixtures give off poisonous gases. Let the pan soak in hot water to clean it.
:::
:::

::: check chk:f3-12-retro-what
What bond does the retro-aldol reaction cut, and what does each of the two pieces carry?
:::

::: check chk:f3-12-retro-pattern
Fructose-1,6-bisphosphate is cut between carbon three and carbon four. Which carbon holds the ketone, and which holds the $\mathrm{-OH}$ that becomes a new carbonyl?
:::

::: check chk:f3-12-retro-products
Name the two three-carbon sugars that aldolase makes from fructose-1,6-bisphosphate, and say what kind of carbonyl each one carries.
:::
