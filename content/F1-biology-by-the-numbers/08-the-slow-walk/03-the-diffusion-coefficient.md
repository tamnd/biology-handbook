---
title: The diffusion coefficient
---

The law $\langle x^2\rangle = 2Dt$ holds one number, $D$, and the number carries all the facts about the molecule and its surroundings. A large $D$ means a quick walk; a small $D$ means a slow one. The [[diffusion-coefficient>]] is measured, not worked out from the walk, and its value is a fact about a given molecule in a given medium at a given temperature. Four things set its size.

A small molecule moves faster than a large one, because it is lighter and slips more easily between its neighbours. A thin, watery medium lets a molecule move faster than a thick, syrupy one. A warm medium is faster than a cold one, because heat is motion, and warmer molecules jiggle harder. And a crowded medium is slower than a clear one, because the molecule must weave past the throng. The crowd inside a cell is the [[macromolecular-crowding]] of Chapter 6, and it slows a large molecule about tenfold.

Put numbers to it, in the units that suit the cell, square micrometres for each second. A small molecule in water, such as a sugar, a signal or dissolved oxygen, has $D$ of about \qty{1000}{\micro m^2/s}, which is \qty{1e-9}{m^2/s} [@milo2015]. A protein is larger, so it is slower: a small jellyfish protein that glows green has $D$ of about \qty{87}{\micro m^2/s} in clear salt water. Inside a living bacterium the same protein has only about \qty{7.7}{\micro m^2/s}, ten times slower, held up by the crowd [@elowitz1999]. As a round number to carry, a protein inside a cell has $D$ of about \qty{10}{\micro m^2/s} [@milo2015].

So two numbers go in your pocket for the rest of the chapter: a small molecule in water, $D \approx \qty{1000}{\micro m^2/s}$, and a protein in a cell, $D \approx \qty{10}{\micro m^2/s}$, about a hundred times slower. Each is good to a factor of a few, an [[honest-range]] and not an exact figure, because the molecule, the medium and the temperature all shift the value.

You can watch the warmth part of $D$ with nothing more than two glasses of water and a drop of food colour.

::: lab lab:f1-08-food-colour (Does warmth speed the spread of a colour?) {kind=home kit=kitchen hazard=0 minutes=40 replicates=3 control="add the same size drop to a third glass at room temperature at the same moment, as a middle case between the warm and the cold" people=none}
*Question.* A drop of food colour spreads through still water by diffusion, with no stirring. Does it spread faster in warm water or in cold?

*Your prediction.* Before you measure, guess: will the colour in the warm glass spread two times, five times, or about the same as in the cold glass? Write your guess down.

::: safety
This lab has no hazard. Use warm water from the tap, not boiling water, so there is no scald. Food colour can stain hands, clothes and worktops, so wipe spills at once. Nothing here is to be eaten or drunk.
:::

*You need.* Two clear glasses of the same size and shape, cold water from the fridge, warm water from the tap. You also need one bottle of food colour with a dropper, a clock or phone timer, and paper to write on.

*Steps.*

1. Fill one glass with cold water and one with warm tap water, to the same depth. Stand both on a table and leave them two or three minutes to go still. Do not stir them.
2. Hold the dropper close above the surface at the centre of the cold glass, and let one drop of colour fall. Start the timer. Do not touch or move the glass.
3. Watch the edge of the colour creep outwards. Note the time when it has crept about a centimetre, or draw the edge on paper at set times, such as every minute.
4. Repeat at once with the warm glass, the same drop, the same way, and time it the same.
5. Do the whole thing three times and take the range of your times, not one reading.

*Analysis.* The colour should creep faster in the warm glass, because warmth raises $D$. You will also see that pure diffusion is slow: over a centimetre it takes many minutes, which is the square law of this chapter at work on a large distance. Any quick swirl you see is a current, set up by a small difference in temperature or by the drop falling, not diffusion. That difference is the lesson of the chapter in one glass: over a long distance a cell cannot wait for diffusion, so it stirs a flow instead.

*What could be wrong.* If you knock the table or breathe on the surface you start a current that beats the diffusion, so keep still. If the warm glass sets up more currents than the cold, it will seem faster for the wrong reason; look for the slow, even creep of the edge, not the fast swirls. Use the same size drop in both glasses, or the larger blob will look faster.

*Next.* Try a third glass at room temperature, between the two, and see whether its creep falls between the warm and the cold. Then try the same drop in cold water and in cold cooking oil, which is thicker, and watch the thicker medium slow the spread.
:::

The two pocket numbers, and the law $\langle x^2\rangle = 2Dt$, are all you need to answer the question that opened the chapter: how long does the walk take? The next section turns the law around and reads off the time.

::: check chk:f1-08-what-sets-d
Name the four things that set the size of the diffusion coefficient $D$. For each, say whether making it larger makes $D$ larger or smaller.
:::

::: check chk:f1-08-protein-vs-small
A protein in a cell has $D$ about a hundred times smaller than a small molecule in water. Give the two separate reasons for the difference, one about the molecule and one about the medium.
:::
