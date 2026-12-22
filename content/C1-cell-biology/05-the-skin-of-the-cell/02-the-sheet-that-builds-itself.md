---
title: The sheet that builds itself
---

Put pure phospholipids into water and shake. Nobody has to fold them. Within seconds they form closed bags with a wall two molecules thick, and biologists use these bags, called liposomes, every day [@alberts2023]. The wall is a **lipid bilayer**: two sheets of lipid laid tail to tail, with the heads of one sheet facing the water inside and the heads of the other facing the water outside. @fig:c1-05-bilayer-cross shows it cut through.

::: figure fig:c1-05-bilayer-cross {fig=c1-05-bilayer-cross width=0.85 alt="A bilayer cut through and seen edge on. Two rows of lollipop shapes face each other tail to tail. The heads make a line on the top and a line on the bottom, with water drawn as small marks above and below. The tails fill a dry middle layer. A scale bar marks the whole as about 4 nanometres across, with the middle oily layer about 3 nanometres."}
The lipid bilayer in cross section. Heads face the water on both sides; the tails make a dry oily layer in the middle. The whole sheet is about \qty{4}{nm} thick. Drawn about ten million times its true size.
:::

::: definition def:lipid-bilayer (Lipid bilayer)
A **lipid bilayer** is a double sheet of lipids. The water-fearing tails of the two sheets face each other and make a dry middle layer. The water-loving heads face the water on each side. This is the frame of every cell membrane.
:::

The sheet is thin. X-ray measurements give the bilayer of a model phospholipid a thickness of \qty{3.91}{nm} [@kucerka2011]. In real cells the value is much the same: the membrane of the endoplasmic reticulum of a rat liver cell is \qty{3.75}{nm} thick, and the plasma membrane at the surface is \qty{4.25}{nm} thick [@mitra2004]. So the skin that holds in everything you are made of is about four millionths of a millimetre across. A sheet of paper is twenty thousand times thicker.

## Why a sheet and not a ball

In Chapter 2 you saw that a large body has little skin for its bulk, because surface grows with the square of a length and volume with the cube. The same way of thinking tells you the shape of the membrane, but now the cost to count is not food but the water-fearing tails left in the open.

Think of a flat round patch of bilayer floating in water. Its two broad faces are all heads, which is just what the water wants. But around the rim the tails are cut off and exposed to the water, and that edge costs energy. The rim is a line, so its length grows with the radius $R$ of the patch. The area of the patch grows with $R^2$. So a wider patch has less rim for its area, and a patch wants to grow. Yet growing never removes the rim. There is one shape with no rim at all: a closed bag. When the patch curls up and its edges meet, the last tails are tucked away and the edge is gone. @fig:c1-05-closing-sheet follows the steps, and @mech:bilayer-closes names them.

::: mechanism mech:bilayer-closes (How a flat sheet closes into a bag)
1. Phospholipids spread in water. Their heads turn to the water and their tails turn to each other. The water-fearing effect drives them.
2. They settle into a flat double sheet. The tails hide in the middle and the heads line both faces. A rim of bare tails is left all around the edge.
3. The rim costs energy, because its tails still touch water. To shrink the rim, the sheet bends.
4. The sheet seals into a closed bag, with no edge at all. Every tail is now hidden, so this is the cheapest shape.

::: figure fig:c1-05-closing-sheet {fig=c1-05-closing-sheet width=1 alt="Four panels. First, loose lipids float in water. Second, they lie in a flat double sheet with a bare rim of tails all round. Third, the sheet bows into a bowl and the rim is smaller. Fourth, the sheet has closed into a round bag with no edge."}
A flat bilayer has a costly rim of exposed tails. It closes into a bag to be rid of the rim. Not to scale.
:::
:::

This is why a cell is a closed bag and not a flat flake, and it is why the membrane heals itself. Poke a fine needle through the membrane and pull it out, and the hole closes at once, because an open edge of tails is a state the lipids will not keep. The same drive seals the two daughter cells when one cell divides.

::: principle prin:membranes-self-assemble (Amphipathic lipids form a closed bilayer by themselves) {scope="phospholipids with two tails, in water" evidence=ev:two-layers-thick}
Phospholipids in water arrange themselves into a double sheet, heads out and tails in, and the sheet closes into a bag with no edge. No machine folds them: the shape is the one that hides the most tails from water. A torn membrane seals itself for the same reason.
:::

## How do we know it is two molecules thick?

The bilayer is far too thin to see with a light microscope, which cannot tell apart two points closer than about \qty{0.2}{\micro m}. Yet the two-layer plan was worked out in 1925, long before anyone could see a membrane, with a dish of water and a ruler, as @fig:c1-05-gorter-grendel shows.

::: evidence ev:two-layers-thick (Is the membrane one molecule thick or two?)
*Question.* The red blood cell is wrapped in a skin of lipid. Is that skin one molecule thick, or two, or more?

*Method.* Evert Gorter and Francois Grendel took red blood cells, whose only membrane is the one at the surface, and washed the lipids out with benzene. They spread the lipid on the surface of water, where it forms a film one molecule thick, and pushed it together until it was packed. They measured the area of that film. Then they worked out the total surface area of the cells they had used.

*Observation.* There was no control group: one cannot build a red cell with a known skin to compare. Instead they repeated the measurement with the blood of several mammals, among them human, rabbit, dog, guinea pig, sheep and goat, and looked for the same answer in all.

*Result.* In every species the film of lipid covered about twice the surface area of the cells it came from [@gorter1925]. Twice the area, from a film one molecule thick, means the skin of the cell is two molecules thick.

*Rules out.* It rules out a skin of lipid one molecule thick. A single layer would have given a film the same area as the cells, not twice.

*Open.* Later work found that the benzene did not wash out all the lipid, and that the true surface of a red cell is larger than Gorter and Grendel thought. The two mistakes happened to pull the answer in opposite ways and nearly cancelled, so the clean result near two was partly luck. The conclusion of a bilayer held, and better methods have since confirmed it.
:::

::: figure fig:c1-05-gorter-grendel {fig=c1-05-gorter-grendel width=0.85 alt="On the left, a small heap of red blood cells with an arrow to a trough of water that holds a thin film of lipid, pushed together by a bar. On the right, two squares: the film is drawn twice the area of the total cell surface, so the skin must be two layers."}
The 1925 experiment. The lipid from the cells, spread one molecule thick, covers about twice the area of the cells. So the skin is two layers. Not to scale.
:::

A membrane holds a great many lipids. Because we know the area that one lipid head takes, we can count them.

::: example ex:count-the-lipids (How many lipids in a patch of membrane?)
A model phospholipid takes up an area of $A = \qty{0.643}{nm^2}$ at the surface of its sheet [@kucerka2011]. A patch of membrane one square micrometre across is $\qty{1}{\micro m^2} = \qty{1e6}{nm^2}$ on each face. One face holds
$$ \frac{\qty{1e6}{nm^2}}{\qty{0.643}{nm^2}} = \qty{1.56e6}{} $$
lipids. The bilayer has two faces, so a patch of \qty{1}{\micro m^2} holds about
$$ N = 2 \times \frac{\qty{1e6}{nm^2}}{\qty{0.643}{nm^2}} = \qty{3.1e6}{} $$
lipids. A small bacterium has a surface near \qty{6}{\micro m^2}, so its skin is built from close to twenty million lipid molecules.
:::

::: check chk:c1-05-heal
A clean cut from a fine needle through a cell membrane heals in a moment, with no repair machine. Which idea of this section explains the healing?
:::

::: check chk:c1-05-thickness-units
The membrane is about \qty{4}{nm} thick. Write this in micrometres, and say how it compares with the \qty{0.2}{\micro m} that a light microscope can just tell apart.
:::
