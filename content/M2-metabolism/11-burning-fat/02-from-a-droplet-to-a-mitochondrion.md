---
title: From a droplet to a mitochondrion
---

Cut a thin slice of fat tissue and look at it under a microscope. You see something like a wall of soap bubbles. Each bubble is a cell, and nearly the whole cell is one drop of fat. The nucleus and all the rest are pressed into a thin rim. Other cells store fat too, in many small droplets, from a tenth of a micrometre in width upwards [@thiam2013].

How does a fat get from there into a mitochondrion of a leg muscle? It has two obstacles. Fat does not mix with water, and blood is mostly water. And a mitochondrion has a membrane that a fatty acid on its carrier cannot pass.

## Three cuts at the edge of a droplet

A droplet is fat with a skin. The skin is one layer of [[phospholipid>|phospholipids]], with their charged heads in the water and their tails in the fat. Enzymes work in water, so they can reach the fat only at this skin. That is one reason why many small droplets are used up faster than one large one: together they have more surface.

::: definition def:m2-11-lipolysis (Lipolysis) {lean="none: a name of a process in cells, not a statement of mathematics"}
**Lipolysis** is the cutting of triacylglycerol with water into three fatty acids and glycerol.
:::

Three enzymes share the work, one ester bond each [@zechner2012]. The first cuts the fat to a glycerol with two tails, and its name says so: *adipose triglyceride lipase*. The second, *hormone-sensitive lipase*, takes the next tail. The third takes the last. The first of the three was found only in 2004: when it was blocked, fat tissue lost much of its power to cut fat [@zimmermann2004]. For decades people had thought that the second enzyme did the first cut as well.

Signals set the pace. Adrenaline makes the cutting faster, and insulin, which rises after a meal, makes it slower. The switch is the one that you met in Volume M1: [[protein-phosphorylation|phosphates]] on enzymes and on proteins of the skin. Chapter 15, One body, many organs, tells which organ gets which signal.

The glycerol is small and mixes with water. It leaves by its own road, which @sec:can-fat-become-sugar follows. The fatty acids need a lift.

## A ride on albumin

Shake oil with water, and the drops run together. In blood such drops would block the smallest vessels. In fact fatty acids travel one by one on albumin, the most common protein of blood plasma. Each albumin has about seven places where a greasy tail fits into a groove between its helices [@vandervusse2009]. So the amount that rides can be large, and the amount that floats freely stays tiny.

At a muscle cell the fatty acids leave the albumin and enter. There an enzyme joins each to coenzyme A. This is the same [[thioester]] bond as in [[acetyl-coa]], with a long chain in place of the short one. The product is called an *acyl-CoA*:

$$ \mathrm{palmitate + CoA + ATP \rightarrow palmitoyl\text{-}CoA + AMP + PP_i}. $$

Look at the ATP. It loses two phosphates at once and becomes AMP. An enzyme then cuts the two phosphates apart, which pulls the step forward [@nelson2021]. Remember this cost, for @sec:counting-the-atp-of-palmitate will charge it.

## The carnitine door

The chain is loaded and stands at the mitochondrion. The enzymes that will cut it are inside, in the matrix. A molecule of coenzyme A is large and charged, and the inner membrane has no way through for a long chain on it. What crosses is the chain on a smaller carrier, *carnitine*. @fig:m2-11-road-and-door shows the whole road above and the door below.

::: figure fig:m2-11-road-and-door {fig=m2-11-road-and-door width=1 alt="Upper strip: a fat droplet in a fat cell, where three plum enzymes, 1 to 3, cut the fat; the blood, where three fatty acids sit on albumin; a muscle cell with a mitochondrion. Lower strip, the door in close-up: two membranes. At the outer one a chain changes from the hexagon of coenzyme A to the triangle of carnitine. It passes the inner membrane through a carrier while a triangle with nothing on it goes back. In the matrix it is on coenzyme A again. A bar marked malonyl-CoA closes the first enzyme."}
The way of a fatty acid from the droplet to the matrix. The hexagon is coenzyme A, the triangle carnitine, and enzymes are plum. Not to scale.
:::

::: definition def:m2-11-carnitine-shuttle (Carnitine shuttle) {lean="none: a name of a transport path in cells, not a statement of mathematics"}
The **carnitine shuttle** carries long fatty acids into the matrix of a mitochondrion. One enzyme moves the chain from coenzyme A to carnitine, a carrier in the inner membrane swaps loaded for empty carnitine, and a second enzyme moves the chain back to coenzyme A.
:::

The first enzyme sits in the outer membrane and is called carnitine palmitoyltransferase 1, or CPT1 for short. The second, CPT2, sits at the inner face of the inner membrane [@houten2010]. The coenzyme A outside and the coenzyme A inside never mix. Only the chain changes place.

Carnitine was first met as a food for beetles. The larvae of *Tenebrio molitor*, the mealworm, needed a substance from yeast or meat to grow, and it was called vitamin Bt after them. It turned out to be carnitine. For healthy people it is no vitamin, because their own cells make it [@lin2024]. What it does became clear in the 1950s, when Irving Fritz saw that it speeds up the burning of fatty acids in liver [@houten2010].

::: check chk:m2-11-two-pools
Coenzyme A in the cytosol is marked with radioactive carbon. The cell burns palmitate for some minutes. Do you expect the mark on the coenzyme A in the matrix? Explain with @fig:m2-11-road-and-door.
:::

## A door with a bolt

A path that starts at a door can be ruled at the door. In the 1970s Denis McGarry and co-workers asked what makes the liver of a fed rat burn little fat, and that of a hungry one much. They suspected a small molecule that a cell has plenty of when it makes fat from sugar: [[malonyl-coa>]], the first building block of a new chain (Chapter 12, Building fats and cholesterol).

::: evidence ev:m2-11-the-bolt (Where does malonyl-CoA stop the burning of fat?)
*Question.* Does malonyl-CoA slow the burning of fatty acids, and at which step?

*Method.* McGarry and co-workers gave marked fatty acids to broken cells of rat liver, with and without malonyl-CoA, and measured how much was burned [@mcgarry1977].

*Control.* They used two fatty acids. Oleate, with 18 carbon atoms, needs the carnitine door. Octanoate, with 8, gets into the matrix without it. All later steps are the same for both.

*Result.* Malonyl-CoA in small amounts stopped the burning of oleate. It did not touch the burning of octanoate.

*Rules out.* A brake on the four steps inside the matrix, or on what follows, for then octanoate would have been stopped too. The brake must sit at the door. The first enzyme, CPT1, was the one that it held.

*Open.* This was a test tube with liver of rats. Muscle has another form of CPT1. How strong the brake is in each tissue of a living animal is another question.
:::

Now see what this means for a whole cell. When there is plenty of sugar, malonyl-CoA is there, new fat is made, and the door is closed. The new chains are not burned as soon as they are finished. When sugar is short, malonyl-CoA falls, and the door opens. One molecule sets both paths, and nobody has to decide anything.

::: check chk:m2-11-who-gets-in
A child is born without a working CPT2. Which of these can its mitochondria still burn: palmitate, octanoate, pyruvate? Which substance piles up?
:::

The chain has arrived in the matrix. It is 16 carbon atoms long, and it hangs on coenzyme A by its acid end.
