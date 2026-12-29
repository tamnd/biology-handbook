---
title: A long bone cut open
---

A cook who wants the marrow asks the butcher to saw the thigh bone along its length. Then the two halves lie on the table like an open book, and you can read them from one end to the other.

In the middle is a tube. Its wall is white, dense and as thick as a pencil. The hollow holds yellow marrow. Towards each end the wall gets thinner, the hollow stops, and the space fills with a fine sponge of bone. Over the outside of both ends lies a layer of smooth, bluish cartilage, for here the bone meets its neighbours.

The parts have names. The tube is the *shaft* (diaphysis), and the two thick parts are the *ends* (epiphyses). The dense wall is *compact bone*, and the sponge is *spongy bone*. The thin skin around the bone is the *periosteum*. It carries vessels and nerves, which is why a kick against the shin hurts so much. By mass, about four fifths of the bone of an adult is compact and one fifth is spongy [@icrp89].

## Why a tube?

Does a hollow bone waste its middle? Bend a ruler and think of the fibres in it. On the outer side of the bend they are pulled, and on the inner side they are pressed. In the middle between the two they are hardly loaded at all. So material near the middle does little work when a bone bends, and material far from the middle does much.

::: example ex:a2-04-tube-or-rod (A rod and a tube of the same amount of bone)
For a round rod of radius $R$, engineers find that the stiffness against bending grows with $R^4$. For a tube, you take away the hollow part of radius $r$, so it grows with $R^4 - r^4$.

Take a solid rod with a radius of 10 mm. Its cut face is in proportion to $10^2 = 100$. Now use the same amount of bone for a tube with an outer radius of 15 mm. The square of the inner radius must be $15^2 - 100 = 125$, so the inner radius is 11.2 mm. The ratio of the stiffnesses is
$$ (15^4 - 11.18^4)/10^4 = (50625 - 15623)/10000 = 3.5. $$
With the same mass, the tube is three and a half times as stiff. The numbers are made up, and close to the size of a shin bone.
:::

Can you go on like this, wider and thinner, without end? The lab below lets you find out with paper.

## One osteon

Look at the compact wall with a hand lens, and you see nothing but white. Under a microscope a thin slice shows rings. @fig:a2-04-long-bone goes from the whole bone to these rings in three steps.

::: figure fig:a2-04-long-bone {fig=a2-04-long-bone width=1 alt="Three pictures from left to right, each a larger view of a part of the one before. Panel a: a thigh bone cut open along its length, with spongy bone in both ends, a hollow with marrow in the shaft and a wall of compact bone. Panel b: a block of the wall with round osteons side by side, each with a dark canal in its middle. Panel c: one osteon, 0.2 millimetres wide, with a central canal that holds a vessel, rings around it, and small dark cells with fine threads between the rings."}
(a) A thigh bone, cut open along its length. (b) A block of its wall. (c) One osteon, cut across, with its vessel and its cells. Each picture is a larger view of the part that is marked in the one before. This is a drawing. A real osteon has more cells and more threads.
:::

::: definition def:a2-04-osteon (Osteon) {lean="none: a term of anatomy"}
An **osteon** is a unit of compact bone: a narrow cylinder of ring upon ring of bone around a central canal with a blood vessel in it. The cylinders run mostly along the bone, side by side.
:::

A typical osteon is about 200 µm thick, two or three hairs side by side. Its canal is about 40 µm wide, and each ring about 7 µm. As a mean, one unit is about \qty{2.5}{mm} long. All these values vary much from place to place [@icrp89]. Side canals join the central canals with each other, with the marrow and with the outer skin of the bone.

::: example ex:a2-04-rings-and-units (How many rings, how many units?)
The wall of the osteon is $(200 - 40)/2 = 80$ µm thick. With rings of 7 µm that makes $80/7 = 11$ rings. The compact bone of the reference man has a volume of about 2,130 cm³, which is 2,130,000 mm³. One unit has about 0.065 mm³ [@icrp89]. So he has about
$$ 2130000/0.065 = 33 \times 10^{6} $$
units, 33 million.
:::

Between the rings sit small spaces, each with one living cell in it: an *osteocyte*. From each cell fine arms run through thin channels in the bone and touch the arms of its neighbours. About nine in ten cells of bone are osteocytes [@hart2020bone]. Pascal Buenzli and Natalie Sims have put the known counts together. An adult skeleton holds about 42 billion osteocytes, and all their arms in a line would be 175,000 km long [@buenzli2015]. That is more than four times round the Earth.

::: estimate est:a2-04-one-cell-one-cube (How much bone does one cell sit in?)
The reference man has $2130 + 580 = 2710$ cm³ of compact and spongy bone. One cm³ is $10^{12}$ µm³. For each of the 42 billion osteocytes there are
$$ 2710 \times 10^{12} / (42 \times 10^{9}) = 64500 $$
cubic micrometres. That is a cube with an edge of about 40 µm, for $40^3 = 64000$. So wherever you put a needle tip into living bone, a cell is within half the width of a hair. A stone has no such thing in it.
:::

## A pipe for each cell

Why does compact bone need so many canals? A cell needs food, and it comes from the blood by [[diffusion-time|diffusion]]. The time for this grows with the square of the distance. A molecule of the size of a sugar needs about 1 millisecond for 1 µm in water.

::: example ex:a2-04-without-canals (A wall with canals and a wall without)
In an osteon no cell is further from the vessel than about 80 µm. The time is about $80^2 = 6400$ milliseconds, or 6.4 seconds.

Suppose that the wall of the thigh bone, 8 mm thick, had no canals. The middle would be 4 mm, or 4,000 µm, from the blood. The time would be $4000^2 = 16000000$ milliseconds, which is 16,000 seconds, more than four hours. In real bone it takes longer in both cases, since molecules can use only the narrow channels. The ratio stays: $(4000/80)^2 = 2500$.
:::

A cell cannot wait four hours for its next sugar. So thick bone and living cells go together only with canals.

But does anything get through these channels? They are narrower than a bacterium.

::: evidence ev:a2-04-red-dye (Do the channels lead from the blood to the cells?)
*Question.* Can molecules from the blood reach the osteocytes inside compact bone, and does their size matter?

*Method.* Melissa Knothe Tate and co-workers gave rats a tracer into the blood. One group got a small red dye, and another a tracer that is much larger. Some minutes later the researchers cut thin slices of the leg bones and looked where the colour lay [@knothetate1998]. The rats were under anaesthesia and did not walk.

*Control.* The two tracers are each other's control. Both went into the same blood for the same kind of bone, and they differ in size.

*Result.* Within minutes the red dye lay in the spaces around the osteocytes. The large tracer hardly entered the compact bone.

*Rules out.* That compact bone is closed. It also rules out that anything in the blood gets in, for then the large tracer would be there too. The bone lets small molecules pass and holds back large ones.

*Open.* The rats lay still. When an animal walks, its bones bend a little, and the fluid in them may be squeezed to and fro. This test does not show how much that helps. For the numbers we used only the summary of the paper.
:::

::: lab lab:a2-04-paper-bones (Paper bones) {kind=home kit=kitchen hazard=0 minutes=60 days=1 replicates=5 people=none control="the same sheet rolled as tight as possible, so that mass and paper are the same and only the width differs"}
*Question.* The same amount of paper can be a thin rod or a wide tube. Which carries more before it gives way?

*Your prediction.* You will roll sheets to a width of about half a centimetre, 2 cm, 4 cm and 6 cm. Which width will carry most?

::: safety
Put a towel or a tray under the hanging cup, and keep your feet away from the place where it will fall. Use a plastic cup, not glass.
:::

*You need.* 20 equal sheets of paper (A4), sticky tape, a ruler and two equal stacks of books. You also need a plastic cup with a handle of string, a spoon or a small measuring cup, and water or rice.

*Steps.*

1. Begin at a long edge and roll five sheets into tight rods, as thin as you can. Close each with three short pieces of tape. This is the control.
2. Roll five sheets to 2 cm, five to 4 cm and five to 6 cm, over a pen, a stick or a bottle. Use the same length of tape.
3. Put the two stacks 20 cm apart. Lay a paper bone across the gap. Hang the cup from its middle.
4. Add water or rice spoon by spoon until the middle has sunk by 1 cm or the bone folds. Write down the number of spoons, and how it gave way.
5. Take the paper bones in a mixed order, not one kind after the other. Test each bone once.

*From counts to an answer.* For each width write the five numbers, the middle one, the smallest and the largest. Draw the four widths on a line and the numbers above them. Do the groups overlap?

*What could be wrong.* The string presses on a small spot, and a wide tube may dent there first. That is a real effect and also a fault of the test. Hang the cup from a strip of card 2 cm wide and see whether the order stays. The layers of paper can slide, which bone does not do.
:::

The calculation says that a wider tube is stiffer. It says nothing about a dent in a thin wall. So expect that the best width is not the widest one. A bone has met the same trade: a thin wall far out is stiff, and it buckles.

::: check chk:a2-04-osteon-without-vessel
The vessel in one osteon is blocked. Which cells suffer first, those near the canal or those at the edge? What could help them?
:::

::: check chk:a2-04-wider-tube
A tube has an outer radius of 20 mm and the same amount of bone as the rod with 10 mm. How large is the inner radius, and how much stiffer is it than the rod?
:::
