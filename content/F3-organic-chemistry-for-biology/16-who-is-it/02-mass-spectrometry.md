---
title: Mass spectrometry
---

The first question is the plainest: how heavy is the molecule? A balance cannot weigh one molecule, because a single molecule is far too light to move a pan. Mass spectrometry weighs it by a trick. It turns the molecule into a charged particle, an ion, and then sorts ions by their mass in an electric and a magnetic field. A heavy ion is harder to bend than a light one, so ions of different mass land at different places, and the instrument counts how many land where. In 1919 Francis Aston built the first such instrument and used it to weigh the isotopes of the elements [@aston1919]. The same idea now weighs the molecules of life.

## The molecular ion gives the mass

In the common method a molecule in the gas meets a beam of fast electrons. One electron is knocked off the molecule, which leaves the molecule with a positive charge and one unpaired electron. This charged whole molecule is the molecular ion. Because it is the whole molecule less one light electron, its mass is the mass of the molecule. The instrument reports mass divided by charge, written $m/z$; for a charge of one, the number read is the mass.

::: definition def:f3-16-mass-spectrometry (Mass spectrometry) {lean="none: a term of chemistry, not a statement of mathematics"}
**Mass spectrometry** weighs a molecule and its pieces. It makes ions from the sample, sorts them by mass divided by charge, $m/z$, and counts how many ions land at each value. The chart is a mass spectrum: a row of vertical lines, one at each $m/z$, as tall as the count of ions there. The tallest line is the base peak.
:::

::: definition def:f3-16-molecular-ion (Molecular ion) {lean="none: a term of chemistry, not a statement of mathematics"}
The **molecular ion** is the whole molecule with one electron removed, written $\mathrm{M}^{+}$. Its $m/z$ is the mass of the molecule, because an electron weighs almost nothing next to an atom. The molecular ion is the line furthest to the right in a simple spectrum, and reading its $m/z$ is the first step: it gives the molecular mass.
:::

@fig:f3-16-mass-spectrum is the mass spectrum of ethanol. The line furthest to the right sits at $m/z$ 46, the molecular ion, and 46 is the mass of ethanol, $\mathrm{C_2H_6O}$: two carbons at 12, six hydrogens at 1, one oxygen at 16, which sum to 46. The first reading, the mass, is done.

::: figure fig:f3-16-mass-spectrum {fig=f3-16-mass-spectrum width=0.92 alt="A mass spectrum drawn as vertical lines on an axis marked mass over charge from 10 to 50 along the page and relative count up the page from 0 to 100. A tall line stands at 31, the base peak, reaching 100. A line at 45 reaches about 40, a line at 46 reaches about 25 and is ringed and labelled the molecular ion, mass 46. Shorter lines stand at 29 and 15. A note reads the molecular ion gives the mass; the gap from 46 to 31 is a lost methyl group of mass 15. A small ethanol structure sits in the corner."}
The mass spectrum of ethanol, a worked illustration with the main lines from the standard spectrum [@mcmurry2023]. The molecular ion at $m/z$ 46 gives the mass. The base peak at 31 is the piece left when a methyl group of mass 15 breaks away. Each line is a charged piece of the molecule.
:::

## The pieces name the parts

The electron beam does more than knock off an electron. It leaves the molecular ion with extra energy, and the ion breaks at its weaker bonds into smaller pieces. Each charged piece lands at its own $m/z$, so the spectrum is a row of lines below the molecular ion. The pattern of the breaks is a fingerprint of the structure, because a molecule breaks where it breaks most easily, often beside a group that can carry the charge well.

Read the gaps. In the ethanol spectrum the molecular ion at 46 has a strong neighbour-piece at 31, a gap of 15. A mass of 15 is a methyl group, $\mathrm{CH_3}$. So the molecule lost a methyl group, and the piece left, at 31, is $\mathrm{CH_2{=}OH^{+}}$, a carbon joined to the oxygen and two hydrogens. The gap names the piece that left, and the piece that stays names part of the skeleton. This is the answer to the prediction in the chapter opening: the broken pieces are lighter than 46, and the gaps between them give the masses of the groups that fell off.

::: example ex:f3-16-read-a-gap (Read a gap in a spectrum)
A molecular ion sits at $m/z$ 60. A strong line sits at 45, and another at 15. What groups do the gaps name?

The gap from 60 to 45 is 15, a methyl group, $\mathrm{CH_3}$. The gap from 60 to 15 is 45, and the line at 15 is itself a methyl group. So the molecule carries at least one methyl group that breaks away, and it leaves behind a piece of mass 45. A mass of 60 with these pieces fits acetic acid, $\mathrm{CH_3COOH}$: the whole acid is 60, loss of the $\mathrm{OH}$ gives 43 and loss of other pieces gives the rest. The gaps point at the parts; the full name needs the other charts too.
:::

## Counting carbons and spotting chlorine

A second reading comes from the isotopes. Carbon is mostly carbon-12, but about 1.1 in 100 carbon atoms are the heavier carbon-13 [@mcmurry2023]. So beside the molecular ion at $\mathrm{M}$ there is a small line one unit heavier, at $\mathrm{M}{+}1$, from the molecules that hold one carbon-13. The more carbons a molecule has, the taller this $\mathrm{M}{+}1$ line, so its height counts the carbons.

::: estimate est:f3-16-count-carbons (Count the carbons from the M+1 line)
The $\mathrm{M}{+}1$ line stands at about 2.2 percent of the molecular ion. How many carbons?

Each carbon adds about 1.1 percent to the $\mathrm{M}{+}1$ line, because about 1.1 in 100 carbon atoms is carbon-13. Divide the height of the line by the height for one carbon:
$$\text{carbons} \approx \frac{2.2\%}{1.1\%} = 2.$$
So the molecule holds about two carbons. The count is a guide, not a proof, because other atoms add a little to the line too, but for a molecule of only carbon, hydrogen and oxygen it is close.
:::

Some atoms shout. Chlorine comes as two common isotopes, chlorine-35 and chlorine-37, in a ratio near 3 to 1. A molecule with one chlorine therefore shows two molecular-ion lines two units apart, $\mathrm{M}$ and $\mathrm{M}{+}2$, in a 3 to 1 ratio. Bromine comes as bromine-79 and bromine-81 in a ratio near 1 to 1, so one bromine gives two lines of nearly equal height two units apart. A glance at the top of the spectrum tells you at once whether a chlorine or a bromine is present. @fig:f3-16-isotope-pattern draws the carbon and the chlorine patterns side by side.

::: figure fig:f3-16-isotope-pattern {fig=f3-16-isotope-pattern width=0.92 alt="Two small mass spectra side by side, each showing only the top end near the molecular ion. On the left, labelled carbon, a tall line at M and a very short line one unit to the right at M plus 1, with a note the M plus 1 line is about 1.1 percent for each carbon. On the right, labelled one chlorine, a tall line at M and a line two units to the right at M plus 2 about one third as tall, with a note chlorine gives M and M plus 2 near 3 to 1. A caption reads the isotopes count carbons and spot a chlorine or a bromine."}
The isotope lines beside the molecular ion. Carbon-13 makes a small $\mathrm{M}{+}1$ line whose height counts the carbons. Chlorine makes an $\mathrm{M}$ and an $\mathrm{M}{+}2$ line near 3 to 1; bromine makes them near 1 to 1. The top of the spectrum reports the heavy atoms.
:::

## The exact mass tells two formulae apart

A simple instrument reads whole-number masses, and two different formulae can share one whole number. Carbon monoxide, $\mathrm{CO}$, and nitrogen gas, $\mathrm{N_2}$, both read 28. A high-resolution instrument reads the mass to several decimal places, and there the two part ways, because the exact masses of the atoms are not whole numbers: carbon is 12.000, oxygen is 15.995 and nitrogen is 14.003 [@mcmurry2023]. So $\mathrm{CO}$ is 27.995 and $\mathrm{N_2}$ is 28.006, and the decimal places pick the right formula. For a molecule of life this one reading often fixes the formula on its own.

::: check chk:f3-16-molecular-ion
In a simple mass spectrum, which line gives the molecular mass, and where does it sit?
:::

::: check chk:f3-16-gap
A molecular ion at $m/z$ 46 has a strong line at 31. What is the mass of the piece that broke away, and what group is it?
:::

::: check chk:f3-16-chlorine
A molecule shows two lines at the top of its spectrum, two units apart, in a ratio near 3 to 1. Which element is present?
:::
