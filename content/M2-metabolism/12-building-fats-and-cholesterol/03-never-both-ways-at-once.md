---
title: Never both ways at once
---

After a meal of rice your liver has more sugar than it can use, and some of it is made into fat. Late in the night the same liver burns fat, and sends part of it out as [[ketone-body|ketone bodies]] for the brain. If both ran at the same time, two carbons would go round in a ring, and the only product would be heat.

What stops that? First see how far apart the two paths are. @cmp:m2-12-making-and-breaking sets them side by side.

::: compare cmp:m2-12-making-and-breaking (Making palmitate and breaking it)
| | Making | Breaking |
| --- | --- | --- |
| Room of the cell | cytosol | matrix of the mitochondrion |
| What holds the chain | the arm of the synthase | coenzyme A |
| Piece of two carbons | goes in from malonyl-CoA, with carbon dioxide leaving | comes off as acetyl-CoA |
| Electrons | taken from 14 NADPH | given to 7 NAD and 7 FAD |
| ATP | 7 spent on carbon dioxide | the worth of 2 spent to begin |
| Tools | one large enzyme (in animals) | several separate enzymes |
| Form of the OH group on the way | the right hand (D) | the left hand (L) |
| When | after a meal rich in sugar | between meals and in long work |
:::

The chemistry is close to a mirror image: join and cut, take electrons and give them. But not one tool is shared. Even the OH group in the middle of the round is a left hand on one path and a right hand on the other [@nelson2021] (Volume F3, Left and right). An enzyme of [[beta-oxidation|beta oxidation]] could not use what hangs on the synthase.

Chapter 1 promised this: a path that builds is not the path that breaks, run backwards. The reason is in the rows on electrons and ATP. Breaking runs downhill. Making has to run downhill too, in the other direction, and for this it takes stronger electrons and more ATP.

::: check chk:m2-12-which-road
In a clear extract of liver NADPH disappears, and the extract stops when you take the bicarbonate away. Which of the two roads runs? Name two more things that you could measure to be sure.
:::

## What a round trip costs

::: example ex:m2-12-round-trip (Make one palmitate and break it again)
Count in ATP, as Chapter 11 does: an NADH in the matrix is worth 2.5 and an FADH₂ 1.5. We count an NADPH like an NADH, for its electrons could have been burned instead.

*Making.* 7 ATP and 14 NADPH: $7 + 14 \times 2.5 = 42$. The road of citrate costs one ATP for each of the 8 acetyl groups: $42 + 8 = 50$.

*Breaking, down to acetyl-CoA.* 7 FADH₂ and 7 NADH, less 2 to begin: $7 \times 1.5 + 7 \times 2.5 - 2 = 26$.

*The loss.* $50 - 26 = 24$. A cell that ran both roads would lose 24 ATP for each chain and have nothing to show for it.

*Set it beside the whole.* Palmitate burned to the end gives 106 ATP (Chapter 11). The 8 acetyl-CoA bring $8 \times 10 = 80$ of them in the citric acid cycle, and $80 + 26 = 106$.
:::

## One molecule at the door

Two rooms are not enough. A new chain could walk through the door into the matrix and be burned as soon as it is made. The door for long chains is the [[carnitine-shuttle]] of Chapter 11. It is the malonyl-CoA of Section 1 that shuts it. @fig:m2-12-door shows both states.

::: figure fig:m2-12-door {fig=m2-12-door width=1 alt="Two halves with the same parts. Left, after a meal: thick arrows lead from sugar through malonyl-CoA to a chain, and a line with a flat end shuts the carnitine door. Right, after a night without food: malonyl-CoA is small and grey, the door is open, and the chain goes through it."}
Malonyl-CoA is a building piece and a signal. While chains are made it shuts the door to the place where chains are burned.
:::

Why is this a good signal? Acetyl-CoA is on both roads, so its amount says little. Malonyl-CoA is on one road only: it goes to fat and hardly anywhere else. If there is much of it, fat is being made. The same molecule binds to the first enzyme of the carnitine door and stops it.

::: evidence ev:m2-12-malonyl-coa-shuts-the-door (Does malonyl-CoA shut the door?)
*Question.* Something in a liver that makes fat holds back the burning of fatty acids. Is it malonyl-CoA, and at which step does it act?

<!-- bhb:allow W002 Foster is a name -->
*Method.* Denis McGarry, Guy Mannaerts and Daniel Foster worked with liver of rats. They gave it oleate, a common long fatty acid, and measured the ketone bodies that came out. Then they added malonyl-CoA [@mcgarry1977].

*Control.* The same test with octanoate. This chain has eight carbon atoms, and it enters the matrix without carnitine. All steps after the door are the same for both.

*Result.* Malonyl-CoA held back the use of oleate and left the use of octanoate as it was. The effect went away when malonyl-CoA was taken out. It worked at concentrations like those that others had found in the liver of fed rats [@mcgarry1977].

*Rules out.* A brake on beta oxidation itself, or on the making of ketone bodies. Either would have stopped octanoate too. The brake sits at the first step of the carnitine door.

*Open.* Tissues differ. The liver needs about ten times more malonyl-CoA than muscle for the same effect [@foster2012].
:::

Muscle makes hardly any fat for the store, and yet it makes malonyl-CoA. There are two carboxylases. One floats in the cytosol and feeds the synthase. The other sits on the outer face of the mitochondrion, close to the door, and what it makes is used as the brake [@wakil2009].

::: check chk:m2-12-short-chain
Why did McGarry and co-workers choose octanoate for the control, and not water?
:::

## Who turns the tap?

So the amount of malonyl-CoA decides, and the carboxylase makes it. This enzyme listens to several voices at once [@wakil2009].

- *Citrate switches it on.* Much citrate in the cytosol means that the matrix has more than it can burn. The raw material turns on its own use.
- *Long chains on coenzyme A switch it off.* They are the end product. This is [[feedback-inhibition]], as in Volume M1.
- *A phosphate switches it off.* When a cell runs low on ATP, a kinase called AMPK puts a phosphate on both carboxylases. Making stops, the door opens, and burning starts. One act does both.

Hormones speak through such phosphates too (Chapter 15, One body, many organs).

::: check chk:m2-12-low-on-atp
A muscle cell uses ATP faster than it makes it. Follow the chain of events from AMPK to the matrix in four steps.
:::

How much fat do people make in this way? Less than many believe. When starch or sugar takes the place of fat in the food, and the energy stays the same, the liver makes hardly more fat. The body burns the sugar first and spares the fat that was eaten. Only when the sugar eaten holds more energy than the body uses in all does making fat from sugar count for much [@hellerstein1999]. The geese of Persoz were stuffed far beyond that point.

A chain of sixteen carbon atoms is lying in the cytosol now. Most of what a cell does with new chains has nothing to do with stores. It needs skin. How does an oily chain become part of a membrane?
