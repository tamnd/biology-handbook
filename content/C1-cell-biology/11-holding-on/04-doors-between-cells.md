---
title: Doors between cells
---

The joins so far hold the sheet together and seal it. None of them lets one cell speak to the next. Yet a sheet of cells often needs to act as one. The muscle cells of the heart must contract in step, or the heart only quivers. The cells of a growing tissue must agree on when to divide. For fast, simple sharing like this, a cell can open a direct door to its neighbour, a **gap junction**: a pair of pores, one in each cell, that line up to make a tunnel from the inside of one cell straight into the inside of the next.

The pore is built from a protein called connexin. Six connexins stand in a ring in the membrane and make a pore called a connexon. A connexon in one cell docks onto a connexon in the cell opposite, and the two make one tunnel that bridges the gap between the cells. The connexin of the heart is connexin-43. @fig:c1-11-gap-junction shows a connexon and the tunnel.

::: figure fig:c1-11-gap-junction {fig=c1-11-gap-junction width=0.85 alt="Left: six connexin proteins seen from above, arranged in a ring around a central pore. Right: the same seen from the side, two rings facing each other across a small gap, their pores lined up into one tunnel that runs from the inside of the upper cell to the inside of the lower cell. A small molecule passes through; a large folded protein is too wide and stays. A ruler marks the narrowest part of the tunnel as 1.4 nanometres."}
Left: six connexins make a ring, the connexon, with a pore down the middle. Right: two connexons dock across the gap to make one tunnel between the cells. The tunnel narrows to about \qty{1.4}{nm} [@maeda2009], wide enough for ions and small molecules but not for a protein. Not to scale apart from the ruler.
:::

## How wide is the door?

The tunnel is narrow. The clearest measure comes from the first connexon whose shape was solved to the atom, connexin-26, by Shoji Maeda and his co-workers. The pore is wide at the mouth, about \qty{4}{nm}, and narrows to about \qty{1.4}{nm} at its tightest point [@maeda2009]. That tight point sets what can pass. A bare ion, a sugar, or a small signal such as the messenger cyclic AMP slips through. A folded protein, which is several nanometres across, cannot. As a rule of thumb, molecules up to about \qty{1}{kDa} pass and larger ones do not [@alberts2023].

How was this known long before anyone saw the pore? Werner Loewenstein and others injected dyes of different sizes into one cell and watched which spread to its neighbours.

::: evidence ev:dye-coupling (How large a molecule can pass between coupled cells?)
*Question.* Molecules pass from one cell to the next through gap junctions. Is there a size above which they stop?

*Method.* Researchers injected a single cell in a sheet with a fluorescent dye and watched, under the microscope, whether the glow spread into the neighbouring cells. They repeated this with dyes of increasing size.

*Control.* A cell with its gap junctions blocked, or a cell with no gap-junction neighbour, keeps the dye to itself. This shows that the spread is through the junctions and not through leaks or shared cytoplasm.

*Result.* Small dyes spread from cell to cell within seconds. Above a size of roughly \qty{1}{kDa} the spread stopped: the dye stayed in the one cell it was put into [@alberts2023].

*Rules out.* It rules out a door with no size limit. The gap junction passes small molecules and holds back large ones.

*Open.* The exact limit depends on the kind of connexin and on the shape and charge of the molecule, not on its mass by itself. The simple figure of \qty{1}{kDa} is an average.
:::

This answers the second question you predicted at the start of the chapter. A small dye injected into one cell spreads to the ring of cells that touch it, and then to their neighbours, through the gap junctions, within a minute. It does not reach the whole sheet at once, and it does not stay in the one cell. A large dye, or a protein, stays where you put it.

::: principle prin:gap (A gap junction passes small molecules between cells) {scope="animal tissues with gap junctions" evidence=ev:dye-coupling}
A gap junction is a tunnel that joins the inside of one cell to the inside of the next. It lets ions and small molecules, up to about \qty{1}{kDa}, pass from cell to cell without entering the space outside. It holds back proteins and other large molecules. So coupled cells share their small signals but keep their large machinery to themselves.
:::

::: example ex:heartbeat (Why the heart beats as one)
A single heart muscle cell, told to contract, would twitch on its own. The heart works only because the cells fire together. Gap junctions made of connexin-43 join the heart cells end to end. The electric signal to contract is a flow of ions, and ions are small, so the signal runs straight from cell to cell through the gap junctions, faster than any outside messenger could carry it. The whole wall of the heart contracts almost at once. When these junctions are damaged, as they can be after a heart attack, the signal takes crooked paths, and the beat can break into a dangerous flutter.
:::

::: check chk:c1-11-why-not-protein
A cell makes a useful protein and its neighbour lacks it. Can the first cell share the protein through a gap junction? Say why or why not, using a number from this section.
:::

::: check chk:c1-11-close-the-door
A cell is injured and its inside fills with calcium and turns acid. Gap junctions close under these conditions. Why is it useful for a healthy cell to shut the door to an injured neighbour?
:::
