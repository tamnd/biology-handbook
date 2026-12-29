---
title: Cells that form no colony
---

Lake Bannoe lies between hills in the southern Urals, and Razumov's tables call it Mauzly. On 8 September 1931 a sample came from the middle of the lake. A plate that got a millilitre of it would show 13 colonies: a neat, clean plate. The filter from the same water held 256,000 cells for each of these millilitres [@razumov1932].

For every colony there were nearly 20,000 cells that did not form one. Where are they?

## Table after table

One pair of numbers could be an accident. @fig:b1-07-plate-anomaly shows eight pairs.

::: figure fig:b1-07-plate-anomaly {fig=b1-07-plate-anomaly width=1 alt="Eight horizontal rows on a scale in powers of ten, from 1 to 1,000 million bacteria in a millilitre. Each row has an open dot for the count on plates at the left, a filled dot for the count under the microscope at the right, and a line between them. The cells for each colony are written at the right end. Sewage, raw 90; sewage, treated 500; River Ural at Navruzova 74; pond in Magnitogorsk 330; River Ural at the second hill 3,100; Lake Seliger 6,000; Lake Mauzly 20,000; Lake Sabakty 32,000."}
Eight waters, each counted twice. Open dots are colonies and filled dots are cells under the microscope. Each step to the right is a factor of ten. The number at the right says how many cells were there for each colony. Data from the tables in [@razumov1932], 1930 and 1931.
:::

Read the figure from top to bottom. In raw sewage one cell in 90 formed a colony. In the clear lakes it was one in 20,000 or fewer. So the cleaner the water, the more the plate misses.

::: evidence ev:b1-07-two-counts (Is the gap a mistake of the method?)
*Question.* Do the cells under the microscope outnumber the colonies because one of the methods is badly done?

*Method.* A. S. Razumov counted samples of many waters twice: stained cells on a filter, and colonies on plates that stood for two days [@razumov1932].

*Control.* One water of Lake Mauzly went through the filter twice, and gave 233,000 and 238,000. So the direct count agrees with itself. And one laboratory used the same food and the same waiting time for all waters.

*Result.* The microscope gave more in each pair of these tables, from about 70 times to about 30,000 times as much. The factor was smallest in sewage and near the shore, and largest in the middle of clear lakes.

*Rules out.* A constant error. A filter that catches dust, or a counter who always sees double, would shift every water by about the same factor. A factor that changes four hundred-fold from water to water says something about the waters and their cells.

*Open.* Which of the missing cells were dead? Razumov could not tell with his stain, and said so. He read a plate count as a count of one group of bacteria, those that like the food of the plate.
:::

In 1985 James Staley and Allan Konopka gave the gap a name that stuck: the *great plate count anomaly* [@staley1985]. An anomaly is something that does not fit.

## Five ways to leave no colony

What happened to a cell that was there and left no spot? Several things can be true at once.

*It was dead.* The tap water with chlorine showed this case. But a clean lake has no chlorine, and there the gap is the largest.

*It came in company.* A clump of thirty gives one colony. This explains a factor of a few, and of thirty in the worst case. It does not explain 20,000.

*It was at rest.* Many bacteria stop dividing when food runs out and wait. Some do not start again on the day when you give them a plate.

*It found the wrong table.* The usual plate was made for bacteria that love rich food. For a cell from a clear lake it is a feast that it cannot use, with too much of most things and nothing of what it needs. Some need a substance that a neighbour makes, and on a plate the neighbour is far away.

*It was slow.* Two days are enough for a cell that divides each half hour. One that divides once a day has made four cells in two days, and four cells are no spot.

::: example ex:b1-07-slow-cells (When does a slow cell become a spot?)
Say that a spot can be seen when it has about a million cells. That is about 20 doublings, since $2^{20} = 1\,048\,576$. The number is a rough choice, for an example.

*A fast cell* divides every 30 minutes. It needs $20 \times 0.5 = 10$ hours.

*A slow cell* divides once a day. It needs 20 days.

*A plate after two days* shows the first and not the second. Nothing is wrong with the slow cell. The person with the notebook went home too soon.
:::

## The most common cell in the sea

How can you test the idea of the wrong table? Give the cells what they have at home, and see whether more of them grow.

::: evidence ev:b1-07-home-food (Do more cells grow when they are fed as at home?)
*Question.* Do the missing cells of sea water fail because they are dead, or because the plate does not suit them?

*Method.* Stephanie Connon and Stephen Giovannoni took coastal sea water and used it, cleaned, as the food as well. It has about a thousandth of the food of a usual laboratory broth. They thinned the water so far that a small well got only a few cells, and looked at about 2,500 such cultures under the microscope after some weeks [@connon2002]. So a cell did not have to make a colony. It had to make some thousands of itself in its own water.

*Control.* The number of cells that went into each well was known from a direct count. From the share of wells with no growth one gets the share of cells that could grow, by the rule of the empty plates.

*Result.* Up to 14 of 100 cells grew. That is 14 to 1,400 times as many as with the traditional ways. Among them were groups that nobody had had in culture.

*Rules out.* That nearly all the missing cells were dead. A dead cell does not start to divide because the food gets thinner.

*Open.* Eighty-six of a hundred still did not grow. Whether they were dead, at rest or badly served, this experiment cannot say.
:::

One of these groups had been known for years by its genes and by nothing else. It was called SAR11, and about a quarter of all the ribosomal RNA genes found in sea water belonged to it. In 2002 Michael Rappé, Connon, Kevin Vergin and Giovannoni had it in culture at last [@rappe2002]. The cell is tiny, about 0.01 cubic micrometres, so an *E. coli* in rich broth has the volume of about 400 of them. Perhaps the most common cell of the ocean had been missing on every plate, and no plate had said so.

## How large is the missing part?

::: definition def:b1-07-uncultured-majority (Uncultured majority) {lean="none: a term from the study of the environment"}
The **uncultured majority** is the larger part of the bacteria and archaea in most places of the Earth: cells, or kinds, that have not been grown in a laboratory. *Uncultured* means that nobody has done it yet. It does not mean that it cannot be done.
:::

You will often read "only one percent of bacteria can be cultured". Be careful with this sentence. It mixes three questions.

::: compare cmp:b1-07-three-questions (Three questions behind the one percent)
| | What is counted | What was found |
| --- | --- | --- |
| Which share of the *cells* in this water makes a colony on this plate? | cells and colonies | from about 1 percent in raw sewage to 0.003 percent in a clear lake [@razumov1932] |
| Which share of the *cells* can grow if the food is right? | cells and growing wells | up to 14 percent in coastal sea water [@connon2002] |
| Which share of the *kinds* has a near relative in some culture? | sequences and lists of cultures | disputed: 35 percent in one study, far fewer in the answer to it [@martiny2019; @steen2019] |
:::

Karen Lloyd and co-workers estimated in 2018 that 81 percent of the microbial cells on Earth belong to genera with no cultured member. In the human body the picture was the reverse: most cells there belong to genera that are in culture [@lloyd2018]. So "how much is missing" depends on the place as well.

A plate still does a large job. It finds the cells that love rich food, and in a kitchen or a waterworks these can be the ones that matter.

::: check chk:b1-07-river-or-lake
For one water the microscope gives 200,000 and the plate 2,700. For another it gives 800,000 and the plate 25. Which share of the cells formed a colony in each? Which water is more likely to be a clear lake?
:::

SAR11 was known by its genes before anybody had seen it grow. So there is a way to count cells without growing them and without looking at them. It has its own ways of going wrong.
