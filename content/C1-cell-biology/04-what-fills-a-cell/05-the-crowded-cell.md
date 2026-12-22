---
title: The crowded cell
---

Go back to @fig:c1-04-opening at the start of the chapter. It is drawn to scale, and the first thing you notice is that there is almost no empty space. This is the half of the first guess that is most wrong. A test tube in a laboratory holds its proteins at perhaps 1 to \qty{10}{mg/mL}, a clear and watery broth. The inside of a cell holds its macromolecules at \qty{300}{} to \qty{400}{mg/mL} [@zimmerman1991]. That is as thick as a strong jelly, or a hundred times the broth in the tube.

At that concentration the big molecules fill 20 to 30 percent of the whole volume [@zimmerman1991]. **Molecular crowding** is this state of the cell: so many large molecules in so little space that a fifth to a third of the room is taken, and no molecule is ever far from a neighbour. The free water is the rest, threaded between the crowd.

How close is the crowd? One short sum makes it real.

::: estimate est:spacing (How far apart are the proteins?)
A cell of \qty{1}{\micro m^3} holds about 3 million proteins (@est:protein-count). Share the volume out equally, and each protein sits in a box of
$$ \frac{\qty{1}{\micro m^3}}{\qty{3e6}{}} \approx \qty{3.3e-7}{\micro m^3}. $$
The edge of that box is the cube root, about \qty{7}{nm}. A middling protein is about \qty{5}{nm} across. So the gap from one protein to the next is about the size of a protein. They almost touch.
:::

This changes two things that a cell depends on: how fast a molecule moves, and how readily two molecules come together.

## Crowding slows the big molecules

In Chapter 2 a protein crossed a small cell in a fraction of a second, moving by a random walk through water. But the water of a cell is not clear. A large molecule setting out across the cytosol must find its way past the crowd, and this slows it down. We can measure the effect.

::: evidence ev:crowding-diffusion (Does a protein move more slowly in a cell than in water?)
*Question.* How fast does a protein wander in the cytosol of a living cell, compared with the same protein in water?

*Method.* Elowitz and co-workers put a glowing protein, the green fluorescent protein, into living *E. coli*. They lit up a small patch of one cell and watched how fast the glow spread back as the proteins wandered. From the spread they found the diffusion coefficient inside the cell.

*Control.* The same protein in plain water has a known, much larger diffusion coefficient, measured in clear solution.

*Result.* In the cell the protein had a diffusion coefficient of about \qty{7.7}{\micro m^2/s} [@elowitz1999]. In water the value is about ten times larger. So the protein wanders about ten times more slowly inside the cell.

*Rules out.* It rules out treating the inside of a cell as plain water when you work out how fast things move.

*Open.* The slowing is not the same for every molecule. A small molecule is held up far less than a large one, because it slips through gaps that stop the large one.
:::

So the crowd acts like thick traffic. A small molecule, like a motorcycle, still gets through quickly. A large one, like a lorry, is held up. This is why the cell can let small signals and fuels move freely while its big machines stay more or less in place.

::: figure fig:c1-04-crowd-diffusion {fig=c1-04-crowd-diffusion width=0.9 alt="Two panels at the same scale, each with a crooked random-walk path from a start dot. Left, marked water: the path is open and reaches far. Right, marked cytoplasm: the same number of steps, but the path is hemmed in by many grey shapes of big molecules and stays near the start. A small molecule path on the right still threads through the gaps and reaches almost as far as in water."}
A large molecule wanders about ten times more slowly in the crowded cytoplasm than in water, because the crowd blocks its way (@ev:crowding-diffusion). A small molecule, threading the gaps, is slowed far less. Both paths have the same number of steps.
:::

## Crowding pushes molecules together

The second effect runs the other way, and it helps the cell. When a fifth to a third of the room is already taken by big molecules, every other molecule has less space to roam. In effect the crowd pushes the remaining molecules together and raises how often they meet. So any change that frees up room is favoured: two molecules joining into one, a loose chain folding into a tight ball, many copies gathering into a machine. Crowding makes all of these happen more readily than they would in a dilute tube [@ellis2001].

This is why a reaction that is slow and half-hearted in a clean test tube can be brisk and complete inside a cell. Biologists who study molecules in the tube now add a crowding agent, an inert filler, to bring the tube closer to the packed state of the cell.

::: principle prin:crowding (The inside of a cell is crowded, and crowding matters) {scope="the cytosol of living cells; the degree of crowding varies" evidence=ev:crowding-diffusion}
Macromolecules fill a fifth to a third of the volume of the cytosol. This crowding slows the movement of large molecules, far more than that of small ones, and it pushes molecules together, so that binding, folding and assembly happen more readily than in a dilute solution.
:::

Now the first guess is fully answered. A cell is mostly water, yes, but it is not a dilute bag. It is a dense working crowd, and the crowding is not a nuisance to be ignored. It is part of how the cell works.

::: check chk:c1-04-small-vs-large
In @ev:crowding-diffusion a large protein was slowed about ten times by the crowd, but a small molecule far less. Using the traffic picture, say why.
:::

::: check chk:c1-04-crowding-folding
A protein folds from a loose chain into a tight ball. Folding makes it take up less room. Would you expect crowding to help folding or to hinder it? Give your reason from @prin:crowding.
:::
