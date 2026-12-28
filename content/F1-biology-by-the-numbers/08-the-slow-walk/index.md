---
title: The slow walk
---

::: figure fig:f1-08-opening-plate {fig=f1-08-opening-plate width=1 alt="Two panels. The left panel, marked what Brown saw, shows one large round grain seen through a microscope, with a jagged track of straight segments joining the places it sat at equal beats of a clock. The track never settles and never heads one way; it doubles back on itself. The right panel, marked why it moves, zooms in on the same grain surrounded by many tiny water molecules. Short arrows strike the grain from every side. At one instant more arrows push from the left than the right, so the grain lurches a little to the right; a moment later the imbalance points elsewhere. The grain is knocked about at random by its unseen neighbours."}
Left, the jiggling track of a grain shed by pollen, recorded at equal beats of a clock, the motion Robert Brown reported in 1827 [@brown1828]. Right, the cause Einstein gave in 1905: unseen water molecules strike the grain from every side, and the chance imbalance at each instant knocks it a little one way, then another [@einstein1905]. The track is a random walk.
:::

In the summer of 1827 the botanist Robert Brown put grains shed by pollen in water under his microscope and saw them tremble without rest [@brown1828]. He thought at first the grains might be alive. So he tried dust ground from rock and from a fragment of the Sphinx, matter dead for ages, and it trembled in the same way. The motion was not life. For most of a century no one could say what it was. Then in 1905 Albert Einstein showed that each grain is knocked about by the water molecules around it, far too small to see, that hit it from every side [@einstein1905]. The grain takes a step each time the push is uneven, and the direction of each step is a matter of chance. In 1909 Jean Perrin measured the trembling grain by grain and counted the molecules doing the knocking [@perrin1909].

This trembling is [[diffusion>]], and it is how most small things move inside a cell. A molecule has no sense of direction and no engine. It is shoved by its neighbours, takes a step, is shoved again, and wanders. This chapter puts a number on that wander. The number carries a surprise, and the surprise is the point of the chapter: the time to wander a distance does not grow in step with the distance, as a walk or a drive would. It grows with the *square* of the distance. Ten times as far is a hundred times as long.

That one rule decides the size of a cell. A small molecule crosses a bacterium in about a thousandth of a second, so quick that a cell can trust diffusion to carry its signals and its fuel from side to side. The same molecule, wandering the length of one of your nerve cells, a metre from your spine to your toe, would take longer than your life. No wall stands between the two. The same law, with the same molecule, turns from a free delivery service into a hopeless one. A cell that must move things far cannot wait for the walk. It has to pump, and push a flow.

## Goals

After this chapter you can:

- describe diffusion as a random walk, a molecule knocked about by its neighbours with no sense of direction and no engine;
- explain why the mean square displacement grows in step with time, so the typical distance grows only as the square root of time;
- say what the diffusion coefficient $D$ measures, and give its rough size for a small molecule in water and in the crowded cell;
- use the rule that the diffusion time grows with the square of the distance, $t \approx x^2/(2D)$, to estimate how long a molecule needs to cross a given distance;
- read that rule across scales, and say why diffusion is quick across a cell but hopeless along a nerve, so a cell must pump and flow rather than wait.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-08-ready
1. What does it mean to say two numbers differ by an order of magnitude? (Chapter 1.)
2. A quantity is squared. If you make it ten times as large, what happens to the square? (School mathematics.)
3. What is the square root of 100, and of 10000? (School mathematics.)
4. A measured number is good to about one figure. What is an honest way to report it, rather than as a single exact value? (Chapter 2.)
5. About how wide is a bacterium such as *Escherichia coli*, and about how wide is one of your own body cells? (Chapter 1.)
:::

## The map of the chapter

The way through the chapter is in @fig:f1-08-chapter-map. The first four stops build the rule, one step at a time, from the random walk to the number you can carry. The last two read the rule across the scales of life and clear up the common mistakes.

::: figure fig:f1-08-chapter-map {fig=f1-08-chapter-map width=0.9 alt="A path with six stops, in two rows, each read from left to right, each with a number and a small icon. One, the jiggling molecule, a short crooked track. Two, the square root of time, a curve that bends over as it rises. Three, the diffusion coefficient, a droplet marked D. Four, time is distance squared over D, a small square. Five, diffusion across scales, three bars of rising height. Six, wrong ideas to watch for, a warning triangle. The first four build the rule; the last two read it across scales and clear up the mistakes."}
Six stops, in the order you meet them. You meet the walk in @sec:the-jiggling-molecule, find the square-root law in @sec:the-square-root-of-time, put a number on it with $D$ in @sec:the-diffusion-coefficient, reach the rule in @sec:time-is-distance-squared-over-d, and read it across life in @sec:diffusion-across-scales and @sec:diffusion-wrong-ideas.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A small molecule crosses a bacterium, about \qty{1}{\micro m} wide, in about a thousandth of a second. One of your body cells is about twenty times as wide. How long to cross it: about twenty thousandths of a second, about four hundred thousandths, or about a second? Write your guess.
2. The same molecule wanders the length of a nerve cell that runs \qty{1}{m} from your spine to your toe. How long: about a minute, about a day, or longer than a human life? Write your guess.

@sec:time-is-distance-squared-over-d answers the first question, and @sec:diffusion-across-scales answers the second.
