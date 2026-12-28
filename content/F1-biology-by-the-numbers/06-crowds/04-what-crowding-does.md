---
title: What crowding does
---

A gap of a few nanometres is not an idle fact. It sets how a molecule moves and how often two molecules meet, and those are the two things a cell lives by. Start with movement. How far does a protein travel, on average, before it runs into another molecule? This distance is the mean free path, and it follows from the number density and the size of the target.

::: estimate est:f1-06-mean-free-path (How far does a protein go before it meets another molecule?)
A molecule on the move sweeps out a tube. It travels until the tube first catches another molecule's centre inside the target area $\sigma$. The mean free path is one over the number density times that area, $\lambda = 1/(n\sigma)$. The number density of proteins is about \qty{4e24}{1/m^3} (that is the \qty{4e21}{} in a litre from @est:f1-06-water-per-protein). Take the target area as $\sigma \approx \qty{7.9e-17}{m^2}$, which is $\pi$ times a protein diameter of \qty{5}{nm} squared. Then
$$ \lambda = \frac{1}{n\sigma} = \frac{1}{\qty{4e24}{1/m^3} \times \qty{7.9e-17}{m^2}} \approx \qty{3e-9}{m} = \qty{3}{nm}. $$
So a protein goes about \qty{3}{nm}, less than one protein width, before it meets another large molecule. Count the smaller molecules too and the free path is shorter still. A protein never gets a clear run.
:::

This is an [[order-of-magnitude]] result, a quick [[fermi-estimate]] of the kind that runs through this volume, and its lesson is plain. A large molecule in a cell cannot move in a straight line for even its own width. It must weave, stop and start, and back up, past a crowd that is never more than a step away. @fig:f1-06-crowd-path shows the two cases side by side: an open walk in clear water, and the same number of steps hemmed in by the crowd.

::: figure fig:f1-06-crowd-path {fig=f1-06-crowd-path width=0.9 alt="Two panels at the same scale, each with a crooked random-walk path starting at a dot. The left panel, marked water, has an open path that wanders far from the start across clear space. The right panel, marked the inside of a cell, has the same number of steps but the path is boxed in by many grey protein shapes and stays close to the start. A second path on the right, in another colour, marked a small molecule, threads through the gaps and reaches much further than the large one."}
The same walk in clear water and in the crowd. A large molecule is held up by the crowd and stays near its start; a small molecule threads the gaps and gets much further. Both walks have the same number of steps.
:::

You can measure the slowing, and it has been done. If you watch a glowing protein spread through a living cell and through clear water, the cell slows it by about tenfold.

::: evidence ev:f1-06-diffusion (Does a protein move more slowly inside a cell than in water?)
*Question.* How fast does a protein wander in the cytoplasm of a living cell, compared with the same protein in clear water?

*Method.* Elowitz and co-workers put the green fluorescent protein into living *E. coli*, lit a small patch of one cell, and watched how fast the glow spread back as the protein wandered. From the spread they found the diffusion coefficient inside the cell [@elowitz1999].

*Control.* The same protein in plain water has a known, much larger diffusion coefficient, measured in clear solution, so the two can be set side by side.

*Result.* Inside the cell the protein had a diffusion coefficient of about \qty{7.7}{\micro m^2/s}. In water the value is about ten times larger. So the protein wanders about ten times more slowly in the crowded cell.

*Rules out.* It rules out treating the inside of a cell as plain water when you work out how fast a large molecule moves.

*Open.* The slowing is not the same for every molecule. A small molecule is held up far less, because it slips through gaps that stop a large one.
:::

So the crowd acts like thick traffic. A small molecule, like a motorcycle, still threads the gaps and gets through quickly. A large one, like a lorry, is held up. This lets a cell keep its small signals and fuels moving freely while its big machines stay more or less in place.

The second effect of crowding runs the other way, and it helps the cell. When a quarter of the room is already taken, every molecule has less space to roam. In effect the crowd presses the rest together and raises how often they meet. So any change that frees up room is favoured: two molecules joining into one, a loose chain folding into a tight ball, many copies gathering into a machine. Each of these gives room back to the crowd, and crowding makes all of them happen more readily than they would in a dilute tube [@ellis2001].

This is why a reaction that is slow and half-hearted in a clean test tube can be brisk and complete inside a cell. Biologists who study molecules in the tube now add an inert filler, a crowding agent, to bring the tube closer to the packed state of the cell [@ellis2001].

::: principle prin:f1-06-crowding (A cell is crowded, and crowding both slows and gathers) {scope="the cytoplasm of living cells; the degree of crowding varies with the cell and its state" evidence=ev:f1-06-diffusion}
Macromolecules fill a fifth to a third of the volume of the cytoplasm, so the mean spacing between large molecules is only a few nanometres. This crowding slows the movement of large molecules far more than that of small ones, and it presses molecules together, so that binding, folding and assembly happen more readily than in a dilute solution.
:::

Now the picture is whole. A cell is mostly water by count, yet it is a dense crowd by the room its large molecules take. The crowd is not a flaw in a drawing to be smoothed away. It slows the large machines, speeds the meetings, and is part of how the cell works at all.

::: check chk:f1-06-traffic
A large protein is slowed about tenfold by the crowd, but a small molecule far less. Using the traffic picture, say why the two are held up so differently.
:::

::: check chk:f1-06-folding
A protein folds from a loose chain into a tight ball, which takes up less room. From @prin:f1-06-crowding, would you expect crowding to help folding or to hinder it? Give your reason.
:::
