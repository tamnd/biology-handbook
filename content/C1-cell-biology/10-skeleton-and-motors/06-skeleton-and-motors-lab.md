---
title: Watch it yourself
---

You cannot see a single motor at home. It is far too small, and it takes its \qty{8}{nm} steps a hundred times a second. But you can see the work of a crowd of motors with your own eyes, in a leaf from an aquarium shop. In the cells of a waterweed, myosin motors walk along actin threads near the wall and drag the fluid of the cell around in a slow loop. This is the cytoplasmic streaming of [[Chapter 2>]]. The green discs in the cell, the chloroplasts, are caught in the loop and carried round, and they are large enough to see. Watch them, time them, and you have measured the work of motors.

Nobody has done this lab with our kit yet, so the result shown here is simulated, and its caption says so. @fig:c1-10-lab-setup shows how to set it up.

::: figure fig:c1-10-lab-setup {fig=c1-10-lab-setup width=0.95 alt="Left: a sprig of waterweed in a jar on a sunny windowsill. Middle: a single small leaf lying flat in a drop of water on a slide, under a cover. Right: a phone with a clip lens held above the slide, with a lamp shining through white paper from below."}
Left: leave the waterweed in the light for a few hours first. Middle: one small leaf, whole, in a drop of its own water. Right: the light comes from below, through white paper. Not to scale.
:::

::: lab lab:streaming (Watch motors move a cell) {kind=home kit=extras number=12 hazard=1 minutes=45 days=1 replicates=5 people=none organisms="egeria-densa" control="a leaf from the same sprig that was kept in the dark overnight, or a leaf dropped for a moment in hot water"}
*Question.* Do the green discs inside a waterweed cell move? If they do, how fast, in micrometres each second? Does the stream stop when the cell is cold or dead?

*Your prediction.* Write down whether you expect the discs to move, and if so, a speed in micrometres each second. Write also what you expect for a leaf that was kept in the dark.

::: safety
An adult handles any hot water. Cover glasses and slides can break: pick up pieces with card and not with your fingers. Never point the phone or the lens at the sun. Do not eat the plant. Wash your hands after you handle pond or aquarium water, and do not touch your eyes or mouth while you work. Pour the used water down the sink, not into a wild pond, because waterweed is an invader in many countries.
:::

*You need.* Kit 1: a phone with a clip lens or a folding microscope, slides, thin covers or clear tape, a dropper, and the printed scale with a line at each millimetre. From a shop: a sprig of waterweed, the kind sold for fish tanks. From the kitchen: a glass, water, a lamp, and a clock or the phone's own clock.

*Steps.*

1. Keep the waterweed in a glass of water in bright light, but not in the direct sun, for a few hours. Warmth and light wake the streaming.
2. Lay the printed scale under the lens and take a photograph. Do not change the zoom again for the whole lab.
3. Pick one of the smallest, youngest leaves near the tip. Lay it flat and whole in a drop of its own water on a slide, and cover it. A young leaf is only one or two cells thick, so you can see right into the cells.
4. Find a cell at the edge of the leaf. You see a wall, and inside it a ring of green discs. Watch one disc for half a minute. In many cells the discs drift along the wall, all the same way, in a slow loop.
5. Record the phone's screen for one minute while you watch one disc. Keep the leaf still.
6. For the control, do the same with a leaf that was kept in the dark overnight, or with a leaf that an adult dropped in hot water for a moment and then cooled. A dead cell does not stream.

*From picture to micrometres.* Open the photograph of the scale on a screen. Count the pixels in one millimetre, as in the lab of [[Chapter 2>]]. Suppose you find 1,200 pixels; then one pixel is $1000/1200 = 0.83$ micrometres.

*Analysis.* Step through the recording. Pick a disc and mark where it is at the start and after a known number of seconds. Measure how far it went in pixels, turn the pixels into micrometres, and divide by the time. Do this for five discs and take the mean and the spread. The speed is a few micrometres each second if your plant is warm and awake.

*What could be wrong.* A disc that is settling or that is pushed by your pressing on the cover is not streaming: a true stream is steady and goes one way round the cell. The drop can dry and the leaf can drift; work quickly. If nothing moves, the plant may be cold or tired, so warm it and give it more light. Your control tells you what a still cell looks like, so that you do not count stillness as a slow stream.

*Cleaning.* Put the leaves in the bin, not in a wild pond. Wash the slides and your hands.

*Next.* Warm one slide gently with the lamp and keep one cool. Is the stream faster when the cell is warm?
:::

@fig:c1-10-lab-streaming shows what to expect, and the table holds one simulated result.

::: figure fig:c1-10-lab-streaming {fig=c1-10-lab-streaming width=0.85 alt="A waterweed cell seen from above: a green wall of chloroplasts around the inside, with arrows showing the discs drifting in a loop, up one side and down the other. Beside it, a graph plots the distance one disc has travelled against time as a straight line, so the speed is steady. The slope is marked as about 4 micrometres per second."}
Simulated streaming in a waterweed cell. The discs go round in a loop. The distance one disc covers grows in a straight line with time, so the stream has a steady speed, here about \qty{4}{\micro m/s}. A random walk would not give a straight line.
:::

| Simulated, disc speed in µm/s | 1 | 2 | 3 | 4 | 5 | Mean | Spread |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Warm leaf, in light | 4.1 | 3.6 | 4.8 | 3.9 | 4.2 | 4.1 | 0.4 |
| Dark or dead leaf | 0.0 | 0.1 | 0.0 | 0.0 | 0.1 | 0.0 | 0.1 |

Now read your number against the chapter. The disc moves in a straight line at a steady speed, not in the crooked path of a random walk. It is carried, not wandering. And the speed, a few micrometres each second, is close to the speed of a single kinesin along its rail, about \qty{1}{\micro m/s} [@maday2014]. The motor here is a different one: myosin, which walks on actin, drives the stream you are watching. But it is a stepping motor too. You are seeing, through a phone, the sum of millions of steps, each some nanometres long.

::: check chk:c1-10-straight-line
In the graph of @fig:c1-10-lab-streaming the distance grows in a straight line with time. Why does this show that the disc is carried by a stream and not wandering at random? What would the graph look like for a random walk?
:::

::: check chk:c1-10-dead-leaf
Why is a leaf dropped in hot water a good control for this lab? Name the part of the cell that the hot water stops, and say why that makes the stream stop.
:::
