---
title: Cells that escape
---

In 2022 biologists described a bacterium that you can pick up with tweezers. It is a white thread about one centimetre long, and it is one cell [@volland2022]. By the rules of this chapter it should starve. Yet it lives on dead leaves in the warm sea of Guadeloupe, and it does well.

Look at how the rules were made. The rule of shape said "with no change of shape". The rule of time said "with no current and no pull". The limit of @sec:what-diffusion-can-feed took a ball that eats in every part of its volume. Each of these words is a door, and @fig:escape-ways shows five kinds of cells that go through one.

::: figure fig:escape-ways {fig=c1-02-escape-ways width=1 alt="A row of five drawings. Flat: a red blood cell from the side. Long: a nerve cell with motors on a track. Stirred: a tube with a stream that goes up one side and down the other. Folded: a cell with a brush of thin fingers on top. Mostly empty: a large cell with a thin living layer around a pale store. In each, short bent arrows mark the short way that diffusion still has to go."}
Five ways out. In each drawing the arrows mark the part of the way that is left to diffusion. In all five it is short. Not to scale.
:::

## Flat: the red blood cell

Your red blood cells carry oxygen, and they must load it and unload it fast. Each one is a disc about \qty{8}{\micro m} wide with a dent on both sides, as in @fig:red-cell-photo. No part of it is far from the skin.

::: figure fig:red-cell-photo {fig=c1-02-red-cell-photo width=0.7 alt="A drawing in the style of an electron micrograph of human red blood cells: discs with a dent in the middle, some lying flat and some on edge."}
Human red blood cells as a scanning electron microscope shows them, in a drawing. Look for a cell on its edge: it shows how thin the disc is.
:::

::: example ex:red-cell (How flat is it?)
A human red cell has the volume $V = \qty{99}{\micro m^3}$ and the surface $S = \qty{149}{\micro m^2}$ [@namvar2021]. Treat it as a flat sheet with the thickness $h$. A sheet has two large faces, so each has half of the surface. The volume is one face times the thickness: half of $S$, times $h$. Turn this round:
$$ h = \frac{2V}{S} = \qty{1.3}{\micro m}. $$
So no point is much more than half a micrometre from the skin. Now compare a ball with the same volume. Its radius follows from the volume of a ball, @prop:sphere-surface-volume:
$$ r = \sqrt[3]{\frac{3V}{4\pi}} = \qty{2.87}{\micro m}. $$
Its surface is $4\pi r^2 = \qty{103}{\micro m^2}$. The real cell has 1.4 times as much skin as it needs to wrap its contents.
:::

The spare skin has a second use. The narrowest blood vessels are thinner than the cell is wide, so it must fold to pass. A full ball cannot fold: it has no skin to spare. A bag that is half empty can.

::: evidence ev:red-cell-tubes (What lets a red cell pass a narrow tube?)
*Question.* Is it the spare skin that lets a red cell pass a narrow channel, or is it the softness of the cell?

*Method.* Researchers pushed human red cells one by one into channels in the shape of a wedge. The place where a cell got stuck gives the narrowest tube that it can pass. They also measured the surface and the volume of the same cells, 2,562 of them.

*Control.* They made some cells stiff with a chemical that ties proteins together. These went into the same channels, mixed with untreated cells, so that all met the same conditions.

*Result.* The untreated cells could pass a tube \qty{3.0}{\micro m} wide. Cells stiffened with a small dose did the same. But cells with less surface for their volume got stuck earlier [@namvar2021].

*Rules out.* In this range of stiffness, softness is not what decides. The ratio of surface to volume is.

*Open.* The channels are not living vessels, and a cell in the body passes them in a flow. Much stiffer cells may behave in another way.
:::

What happens to a person whose red cells lose this spare skin?

::: case case:round-red-cells (A girl with round red cells)
A girl was born in Morocco after a normal time in the womb. On her second day her skin was yellow. Her blood held much of the yellow waste that is made when red cells break. On day 30 she had less than half of the red blood pigment that she was born with. Her mother had the same condition, hereditary spherocytosis, and doctors had removed her spleen years before [@mbarki2026]. In this condition the membrane of the red cells is badly anchored to the net of proteins below it. It is lost in small pieces, and the cells become round, as in @fig:spherocyte-photo. The girl received red cells from a donor, and her blood recovered. This story explains a disease. It is not medical advice.
:::

::: figure fig:spherocyte-photo {fig=c1-02-spherocyte-photo width=0.7 alt="A drawing of a stained blood smear. Most red cells are pale in the middle. Several are smaller, darker and evenly coloured, because they are round."}
Blood of a patient with hereditary spherocytosis, in a drawing. The small dark cells with no pale centre are round ones. The pale centre of the others is the dent of the disc.
:::

::: example ex:chain-round-cell (From a lost piece of membrane to yellow skin)
Follow the chain, and say each link aloud. The membrane loses small pieces, so the surface falls. The volume falls less, so the surface-to-volume ratio falls. The cell becomes rounder and has no skin to spare. It cannot fold through the narrow gaps in the spleen, so it is held there and destroyed. More cells break than the body can replace: the blood carries less oxygen, and the child is pale and tired. The red pigment of the broken cells turns into a yellow one, faster than the liver can clear it: the skin turns yellow. And why was the mother's spleen taken out? The round cells stay round, but the place that destroys them is gone.
:::

## Long: the nerve cell

The nerve cells that move your toes start in your back and end in your foot. Each has an arm, the axon, that is up to a metre long [@maday2014]. The axon is only some micrometres thick, so food crosses its side without trouble. But most of its proteins are made at the other end, in the back.

::: example ex:axon (A metre by chance, a metre by motor)
A protein has $D = \qty{1.0e-11}{m^2/s}$, which is \qty{10}{\micro m^2/s}, and the axon has $L = \qty{1.0}{m}$. By diffusion the protein needs
$$ t = \frac{L^2}{2D} = \qty{5.0e10}{s}, $$
which is about 1,600 years. By motor it is another story. A motor protein walks along the axon with its cargo at about $v = \qty{1.0e-6}{m/s}$, one micrometre in each second [@maday2014]. Then
$$ t = \frac{L}{v} = \qty{1.0e6}{s}, $$
which is 12 days. The fastest cargo goes several times as fast.
:::

The motors use fuel at every step, and diffusion is free. When is the fuel worth it? The time of a walk with a goal grows with $L$, and the time of a random walk grows with $L^2$. In @fig:motor-or-diffusion the two lines cross where $L/v = L^2/(2D)$, at $L = 2D/v$. For our protein that is \qty{20}{\micro m}, the size of an ordinary cell. Below it the free way is also the fast way. Far above it only the motor arrives.

::: figure fig:motor-or-diffusion {fig=c1-02-motor-or-diffusion width=0.85 alt="A chart with powers of ten on both axes, distance from 1 micrometre to 1 metre and time. The line for diffusion rises two steps for each step across, the line for a motor rises one. They cross at 20 micrometres. At one metre diffusion reads 1,600 years and the motor 12 days. A drawing of a nerve cell with its long axon runs along the distance axis."}
Time to carry a protein over a distance, by diffusion and by a motor at \qty{1}{\micro m/s}. The lines cross at \qty{20}{\micro m}. Follow both to the length of a nerve cell in your leg.
:::

## Stirred: the stonewort and the seaweed

Stoneworts grow like a small forest on the floor of clean lakes. Between two rings of branches the stem of *Chara corallina* is a single cell, up to \qty{10}{cm} long and up to \qty{1}{mm} thick [@goldstein2015]. Put one under a school microscope and you see its contents flow, up one side and down the other, all day. This flow is called **cytoplasmic streaming**. @fig:chara-streaming follows it in four steps.

::: mechanism mech:streaming (How a stonewort cell stirs itself)
1. Bundles of fine threads of the protein actin lie along the wall of the cell. The motor protein myosin sits on small sacs in the cytoplasm and walks along the threads. Its fuel, ATP, drives it.
2. The sacs move, and they drag the fluid around them. So the whole layer of cytoplasm slides along the wall. The threads point up on one half of the cell and down on the other, so there are two streams.
3. The moving layer drags the contents of the large vacuole in the middle. Friction between the layers drives this flow, with no motors in it.
4. A molecule rides along the cell with the stream. It crosses only the last short way, from the stream to the place where it is used, by random motion.

::: figure fig:chara-streaming {fig=c1-02-chara-streaming width=1 alt="Four panels of one long cell. 1: a motor with a sac on an actin thread near the wall. 2: the layer of cytoplasm slides up on the left and down on the right. 3: the store in the middle turns with it. 4: one molecule rides far along the cell and then takes a short crooked path to the wall."}
The number of each panel is the number of the step. In the first three panels look at what drags what. Not to scale.
:::
:::

The stream goes up to \qty{100}{\micro m/s}. At that speed \qty{10}{cm} takes \qty{1000}{s}, about 17 minutes. A small molecule with a $D$ of about \qty{1000}{\micro m^2/s} would need 58 days by diffusion.

A tropical seaweed goes further still. *Caulerpa taxifolia* has a creeping stem, green leaves that look like feathers, and holdfasts like roots, as in @fig:caulerpa-photo. The stem can be more than a metre long. There is not one wall across it from end to end: the whole seaweed is one cell, with a great many nuclei [@ranjan2015]. Such a cell is called a coenocyte. Bands of cytoplasm run through it in both directions [@goldstein2015].

::: figure fig:caulerpa-photo {fig=c1-02-caulerpa-photo width=0.75 alt="A drawing of a dense bed of bright green, feather-shaped fronds on a sandy sea floor. Creeping stems on the sand join the fronds."}
*Caulerpa taxifolia*, in a drawing. In 2000 it was an invader in a lagoon in California. Each feather, with the stem that joins it to the next, is part of one cell.
:::

## Folded: the lining of the gut

The cells that line your small intestine must take in the food of the whole body. The side of each cell that faces the food is a brush of thousands of thin fingers, as in @fig:microvilli-photo. One finger is a **microvillus**. Its membrane is supported by threads of actin inside. The wall of the intestine also has larger folds. In people, the large fingers of the wall and the microvilli together make the surface 60 to 120 times as large [@helander2014].

::: figure fig:microvilli-photo {fig=c1-02-microvilli-photo width=0.7 alt="A drawing in the style of an electron micrograph of the top of cells from the intestine. A dense, even brush of fine parallel fingers covers the upper edge of each cell."}
The brush of a gut cell as an electron microscope shows it, in a drawing. Each finger is a microvillus. The volume of the cell hardly changes, and the surface grows many times.
:::

## Mostly empty: the onion and the giant bacterium

Look at a skin cell of an onion in @fig:onion-section. It is a box about a third of a millimetre long, and it looks huge beside your own cells. But most of it is a [vacuole]{.idx}, a bag of water with salts and sugars. The cytoplasm, where the work is done, is a thin coat on the inside of the wall. For food, only the coat counts.

::: figure fig:onion-section {fig=c1-02-onion-section width=0.85 alt="A long onion cell cut lengthwise. A thick wall, a thin coat of cytoplasm with the nucleus pressed to one side, and a large pale vacuole that fills the middle. The arrow from the skin to the farthest living point is very short."}
An onion skin cell, cut open. Colour marks the living layer. The arrow shows the longest way that a food molecule must go to reach a place where it is used. Not to scale.
:::

The bacterium of the tweezers uses the same way out, and more. Here is its card.

::: organism org:t-magnifica {organism=thiomargarita-magnifica fig=fig:thiomargarita}
Size: a thread \qty{9.7}{mm} long on average, and up to \qty{20}{mm} [@volland2022]. Genome: about 12 million base pairs, in hundreds of thousands of copies in one cell. Home: sunken leaves of the red mangrove in Guadeloupe. Why biologists study it: it is far larger than the size that calculations had given as the limit for a bacterium. It does not yet grow in a laboratory.
:::

::: figure fig:thiomargarita {fig=c1-02-thiomargarita width=0.9 alt="On the left a white thread stands on a brown leaf, with a bar of 2 millimetres, and buds at its tip. On the right a cut across it shows a wide pale vacuole and a thin outer layer with small dots, some marked as sacs with DNA. The layer is marked 3 micrometres."}
*Thiomargarita magnifica*. Left: the whole cell. Right: a cut through it. The living layer at the edge is only about \qty{3}{\micro m} thick. The dots are its sacs with DNA.
:::

A vacuole fills 73 percent of the cell. The cytoplasm at its edge is a layer about \qty{3.3}{\micro m} thick [@volland2022]. A bacterium has no motors that carry goods along the inside. But a protein crosses this layer in about half a second. And it does not have to come from far: copies of the DNA lie all along the cell in small sacs, together with ribosomes. So each part of the cell makes its own proteins.

## Five ways, one idea

::: compare cmp:ways-out (Five ways around the limit)
| | What is different | Example | What is left to diffusion |
| --- | --- | --- | --- |
| Flat | Thin in one direction | Red blood cell | About half a micrometre |
| Long | Thin in two directions; motors for the third | Nerve cell in the leg | The width of the axon |
| Stirred | A stream carries the cargo | Stonewort, *Caulerpa* | From the stream to the place of use |
| Folded | More skin on the same volume | Gut cell | The same way as before, through more doors |
| Mostly empty | A thin living layer around a store | Onion cell, *Thiomargarita magnifica* | The thickness of the layer |
:::

None of these cells breaks the law of diffusion. Each one keeps the last step short. Some do more than one thing: the onion cell also streams, and the giant bacterium is long as well as mostly empty.

Did these giants come from one giant ancestor? Put them on the tree of life. The giant bacterium, the two green algae and the animals sit on branches that are far apart, and most of their relatives have small cells. The simplest reading is that large cells arose many times. Each line found a way with the parts that it had: the algae with motors, the bacterium with no motors but many copies of its DNA.

::: check chk:which-way
A muscle cell of your thigh can be several centimetres long, and it has hundreds of nuclei along its length. Which of the giants above does it resemble, and what do the many nuclei help with?
:::

::: check chk:stream-stops
A drug stops the myosin of a stonewort cell, and the stream stands still. Which parts of the cell get into trouble first? What do you need to know to say how soon?
:::

::: check chk:flat-limit
Can a flat cell be as wide as a dinner plate and still live by diffusion? Say which rule allows it, and what else might go wrong.
:::
