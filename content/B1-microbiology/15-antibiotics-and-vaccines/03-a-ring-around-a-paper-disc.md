---
title: A ring around a paper disc
---

A laboratory in a hospital has bacteria from a patient and a shelf of medicines. Which of them stops *these* bacteria? The name of the species is not enough, for two strains of one species can differ. Somebody has to ask the bacteria themselves, and to ask in the same way in each hospital, so that the answers can be compared.

The most common way to ask is a sheet of jelly and some small paper discs. Fleming did a first version of it in 1929, with a channel of mould juice in the jelly and lines of bacteria drawn up to it.

## How the ring comes about

Bacteria are spread evenly over a plate, so that by the next day they form a lawn, a dull sheet without gaps. Before they grow, paper discs with medicine are laid on. Each disc is as wide as a pea and has its own medicine. The plate goes into the warmth overnight. In the morning there are clear rings in the lawn.

::: definition def:b1-15-inhibition-zone (Zone of inhibition) {lean="none: a term of laboratory medicine"}
A **zone of inhibition** is the clear area round a source of a substance in which the bacteria of a lawn have not grown. Its size is given as the width from edge to edge, with the disc in it.
:::

Two things run at the same time. The medicine goes out from the disc by [[diffusion]], so the jelly near the disc has much of it and the jelly far away has little. And the bacteria divide. After some hours they are so many that the medicine can no longer hold them. The edge of the ring lies where the medicine, in the hours that counted, came up to the lowest concentration that stops these bacteria. After that nothing moves the edge. The lawn is there, and it stays.

So the ring turns a question about *concentration*, which nobody can see, into a question about *distance*, which a ruler can answer. More sensitive bacteria are stopped by less medicine, and there is less medicine further out. Their ring is wider.

::: example ex:b1-15-halving (From a concentration to a ring)
The numbers here are made up and easy. A disc is \qty{6}{mm} wide. At its rim the jelly has 64 units of the medicine, and each \qty{3}{mm} further out it has half as much.

*How wide is the ring if 8 units stop the bacteria?* From 64 to 8 are three halvings, because $64/2^3 = 8$. Three steps of \qty{3}{mm} make \qty{9}{mm}. The ring reaches \qty{9}{mm} beyond the disc on each side, so its width is $6 + 2 \times 9 = 24$, which is \qty{24}{mm}.

*And if it takes 16 units?* Two halvings, \qty{6}{mm} on each side, a width of \qty{18}{mm}.

*And if it takes 64?* There is no step at all. The "ring" is the disc itself, \qty{6}{mm}. The bacteria grow up to its rim.

Each time the bacteria need twice as much, the ring loses \qty{6}{mm}. In a real plate the fall is not so even, and it changes with time. But the rule holds: the width falls by about the same step for each doubling of the concentration that stops the bacteria.
:::

## Read the plate

@fig:b1-15-disc-plate shows a plate on the left. The bacteria are the harmless laboratory strain *E. coli* K-12, and the four medicines are called A to D. The plate and its numbers are made up. Take the scale bar and read the four rings before you go on.

::: figure fig:b1-15-disc-plate {fig=b1-15-disc-plate width=1 alt="Panel a: a round plate with an even grey lawn and four paper discs. A clear ring round A is 24 millimetres wide, one round B 17, one round D 12, and C has none. A scale bar shows 20 millimetres. Panel b: concentration against the distance from the rim of a disc. A curve starts at 64 units and halves every 3 millimetres. A dashed line at 8 units meets it at 9 millimetres, one at 32 units at 3 millimetres."}
(a) A drawn plate with a lawn of *E. coli* K-12 and discs with four medicines. (b) The curve of the worked example. Where the line of the stopping concentration meets the curve, the ring ends: at \qty{9}{mm} for sensitive bacteria, at \qty{3}{mm} for bacteria that need four times as much. All numbers are made up.
:::

You should find 24, 17, 6 and \qty{12}{mm}. Now the question from the start of the chapter: which medicine works best? If you say A because its ring is the widest, you have measured something else as well. A small molecule that dissolves well runs further through the jelly than a large one. One disc holds more substance than another. And the body is no jelly: one medicine reaches the bladder in plenty, another hardly gets there.

Therefore nobody compares ring with ring. Each ring is compared with a limit of its own. Such a limit is found once for each medicine and each group of bacteria, from many strains and from what happened to patients. @cmp:b1-15-limits has made-up limits for our plate.

::: compare cmp:b1-15-limits (The plate with its limits, made up)
| | Ring | Counts as sensitive from | Reading |
| --- | --- | --- | --- |
| medicine A | \qty{24}{mm} | \qty{27}{mm} | not sensitive |
| medicine B | \qty{17}{mm} | \qty{14}{mm} | sensitive |
| medicine C | \qty{6}{mm}, the disc | \qty{12}{mm} | not sensitive |
| medicine D | \qty{12}{mm} | \qty{18}{mm} | not sensitive |
:::

The second widest ring belongs to the only medicine that is worth thinking of, and the widest ring belongs to one that is not.

## The same question, asked in the same way

The limits hold only if each laboratory makes the plate in the same way. A thicker jelly gives a smaller ring, because the medicine also goes downwards. More bacteria at the start give a smaller ring, for the lawn is there sooner. In 1966 Alfred Bauer, William Kirby and their co-workers in Seattle wrote down one fixed way, with one jelly, one thickness and one density of bacteria [@bauer1966]. Hospitals all over the world still work after their description, with limits that committees revise year after year.

Each day a second plate goes with it. It carries a strain with a known answer. If its rings have the wrong width, the plates of the patients are not read that day. It is the control, and it tests the test.

::: remark rem:b1-15-ring (A ring is read against its own limit)
The width of a ring says how sensitive the bacteria are to *one* medicine. Rings of two medicines cannot be compared without the limits of both.
:::

What does "sensitive" promise? It says that a usual amount in the patient will probably be enough to stop these bacteria. It says nothing about allergies, the kidneys or other medicines of the patient, and nothing about whether a medicine is needed at all. The plate answers the question of the microbiologist. The question of the patient goes to the doctor.

::: check chk:b1-15-thick-jelly
Somebody pours the jelly twice as thick by mistake. Will the laboratory call too many strains sensitive or too few? What would show the mistake?
:::

::: check chk:b1-15-colony-in-the-ring
In the clear ring of a medicine stand two single colonies. Give two explanations, and say how you would tell them apart.
:::
