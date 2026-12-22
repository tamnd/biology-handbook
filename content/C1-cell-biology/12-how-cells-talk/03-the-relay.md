---
title: The relay and the second messenger
---

The receptor has changed shape. Now the news must travel from the skin to the machinery that makes the heart beat, and it must grow on the way. This is the work of the relay. For the G protein coupled receptor of the heart, the relay runs through a small molecule made inside the cell, cyclic AMP. Follow it in @fig:c1-12-camp-relay.

## From receptor to a messenger inside

When adrenaline binds the beta-receptor, the receptor switches on a G protein docked against it on the inside. The G protein is a switch with a timer: it is on while it holds a molecule called GTP, and it turns itself off after a while by cutting the GTP. While it is on, it switches on an enzyme in the membrane, adenylyl cyclase. That enzyme takes ATP, the same ATP that carries energy all over the cell, and makes it into a small ring-shaped molecule, cyclic AMP. Cyclic AMP then spreads into the cell and switches on a kinase, which adds phosphate tags to the proteins that do the work.

::: figure fig:c1-12-camp-relay {fig=c1-12-camp-relay width=1 alt="Five panels in a row across a strip of membrane. Panel 1, adrenaline binds the receptor. Panel 2, the receptor pushes a three-part G protein, which releases its off-marker and takes an on-marker, then splits; one part slides away along the inside of the membrane. Panel 3, that part docks on adenylyl cyclase and switches it on. Panel 4, adenylyl cyclase turns many ATP molecules into many small rings of cyclic AMP, drawn as many dots spreading into the cell. Panel 5, the rings switch on a kinase, which adds phosphate tags to target proteins. The adrenaline stays outside throughout."}
The cyclic AMP relay of @mech:camp-relay. Read it as a bucket chain. Each panel hands the news to the next, and at panel 4 one enzyme makes many copies of the messenger, so the chain widens.
:::

::: mechanism mech:camp-relay (How a fright becomes cyclic AMP in a heart cell)
1. Adrenaline binds the outer pocket of the beta-receptor. The receptor changes shape, as in @fig:c1-12-beta2-structure, and its inner part opens a place for a G protein.
2. The G protein docks and lets go of its off-marker, GDP, and takes an on-marker, GTP, from the cytoplasm. Now switched on, it splits into two parts, and one part slides away along the inside of the membrane.
3. That part reaches adenylyl cyclase, an enzyme in the membrane, and switches it on.
4. Adenylyl cyclase takes ATP and makes cyclic AMP, a small ring, and goes on making it, many copies, for as long as it stays switched on. Cyclic AMP is the messenger that now spreads into the cell.
5. Cyclic AMP binds a kinase, protein kinase A, and switches it on. The kinase adds phosphate tags to its target proteins. In the heart these tags let more calcium into the cell at each beat, so the heart beats harder and sooner.

::: figure fig:c1-12-gpcr-cycle {fig=c1-12-gpcr-cycle width=0.85 alt="A circle of four states of the G protein. Top, off and whole, holding GDP. Right, pushed by the lit receptor, it drops GDP. Bottom, it takes GTP and splits, and the active part leaves to switch on adenylyl cyclase. Left, the active part cuts its own GTP to GDP, switches off, and rejoins. An arrow marks the step where the receptor can switch on the next G protein."}
The G protein as a switch with a timer, the loop inside step 2 and step 3. The receptor leaves the G protein switched on and is free to switch on the next one. The G protein switches itself off by cutting its GTP. The figure is drawn out in full in Volume C4.
:::
:::

The molecule that carries the news inside the cell, here cyclic AMP, is a **second messenger**. The first messenger is the signal molecule outside, adrenaline. The second messenger is the small molecule that the receptor's work makes inside. The name marks the hand-off: the first messenger never enters, and a different, inside molecule takes the news on. @fig:c1-12-camp-molecule shows cyclic AMP. It is made from ATP by closing a ring, and it is small enough to spread through the cell quickly.

::: figure fig:c1-12-camp-molecule {fig=c1-12-camp-molecule width=0.5 alt="The structure of cyclic AMP: an adenine base, a five-carbon sugar, and a single phosphate that bridges two carbons of the sugar to close a ring. Beside it, for comparison, ATP with its chain of three phosphates, and an arrow from ATP to cyclic AMP marked by the enzyme adenylyl cyclase."}
Cyclic AMP, formula C10H12N5O6P, mass \qty{329}{g/mol} [@pubchem]. One enzyme makes it from ATP by closing the phosphate into a ring. A second enzyme later opens the ring and ends the message, as @sec:one-signal-a-big-response shows.
:::

## How we know that a second messenger exists

That a small inside molecule carries the message was not obvious. It was found by taking the cell apart.

::: evidence ev:cyclic-amp (Is there a messenger inside the cell between the hormone and the response?)
*Question.* A hormone makes the liver break down its stored sugar. Does the hormone act straight on the sugar-breaking enzyme, or through something made inside the cell?

*Method.* Sutherland and Rall broke liver cells open and split the pieces into a part with membranes and a part without. They added the hormone to the membrane part, then took the small molecules that this part made and added them to the part without membranes, which held the sugar-breaking machinery [@sutherland1958].

*Control.* The part without membranes, given the hormone directly, did little. The part with membranes made the sugar-breaking machinery work only after it had first met the hormone and made its small molecule.

*Result.* The membrane part, once it met the hormone, made a small, heat-stable molecule. That molecule, added on its own to the other part, switched on the sugar-breaking machinery without any hormone present. The molecule was cyclic AMP [@sutherland1958].

*Rules out.* It rules out the hormone acting straight on the final enzyme. A messenger made inside the cell stands between them.

*Open.* This work was in broken cells. It did not yet show the receptor, the G protein or the cyclase as separate steps; those came later. The idea that a second messenger carries the news was the lasting result.
:::

This is one of the founding results of the subject, and it won a Nobel prize. Every second messenger found since fits the same plan: the signal stays outside, and a small molecule inside carries the news on.

## Calcium, the other great messenger

Cyclic AMP is not the only second messenger. The other that a beginner should know is the calcium ion. A cell holds the calcium in its cytoplasm low, far below the level outside and in its stores. A signal can open gates, and calcium floods in from outside or from a store within the cell. The sudden rise is the message. Proteins that wait for calcium catch it and act.

Calcium is the messenger that makes a muscle contract, that fires the release of a nerve signal, and that starts an egg's development when a sperm arrives. Because the cell keeps the resting level so low, even a small flow gives a sharp, clear rise, and the cell can pump the calcium back out or back into its store to end the message. Often the rise is not steady but comes in spikes and waves, as in @fig:c1-12-calcium-spike, and the rate of the spikes carries meaning, as a later volume on signalling dynamics explains.

::: figure fig:c1-12-calcium-spike {fig=c1-12-calcium-spike width=0.75 alt="A graph of calcium level in the cytoplasm against time. A flat low line, then a sharp tall spike, a fall, a pause, another spike, and another, evenly spaced. Below the graph, a cell is drawn at three moments: dark (low calcium), bright at a spike, dark again, showing the whole cell lighting up and fading."}
Calcium in the cytoplasm, drawn after many such recordings. The resting level is so low that each opening of a gate gives a sharp spike. The cell then pumps the calcium away and the level falls. In many cells the spikes repeat, and their rate carries the message.
:::

Cyclic AMP and calcium answer the second part of the plan from @sec:a-fright-reaches-the-heart. The relay is not one long wire but a small molecule, made or let in at the skin, that spreads the news through the whole cell at once. Because it is made by an enzyme, a little signal can make a lot of messenger. That is how one adrenaline molecule becomes a large response, and it is the subject of the next section.

::: check chk:c1-12-why-second
Why is cyclic AMP called a *second* messenger and not simply the messenger? Say what the first messenger is and why the word order matters.
:::

::: check chk:c1-12-low-calcium
A cell spends energy all the time to keep the calcium in its cytoplasm low. How does paying this price make calcium a better messenger?
:::
