---
title: Mass over charge
---

A joker has built a scale that shows the weight of all who stand on it, divided by the number of people. It shows 60. Do two people of 120 together stand there, or one person of 60? The number does not say. You have to count heads.

A mass spectrometer is this kind of scale. An electric field pulls twice as hard on two charges, so a molecule with two of them behaves like one with half the mass and a single charge.

::: definition def:f7-14-mass-to-charge (Mass-to-charge ratio) {lean="none: a term of laboratory work"}
The **mass-to-charge ratio** of an ion, written $m/z$, is its mass in daltons divided by the number $z$ of its elementary charges. A peptide of mass $M$ that carries $z$ extra protons has

$$\frac{m}{z} = \frac{M + 1.00728\, z}{z} = \frac{M}{z} + 1.00728$$

where 1.00728 is the mass of a proton.
:::

In words: the mass is shared out among the charges, and each charge brings its own proton along. With one charge you see the mass plus one proton. With two you see *half* the mass plus one proton, and with three a third of it plus one proton.

::: example ex:f7-14-one-two-three (One peptide, three places)
The coloured piece NTDGSTDYGILQINSR has the mass 1752.828, from the atoms.

*One proton.* $1752.828/1 + 1.007 = 1753.835$.

*Two protons.* $1752.828/2 + 1.007 = 877.421$.

*Three protons.* $1752.828/3 + 1.007 = 585.283$.

*And the measurement?* In the open file this peptide was picked at 877.4216. The calculated value with more digits is 877.4212, so the two differ by 0.0004.

*What to keep.* One kind of molecule can stand at three places of one chart. Three peaks are not three peptides.
:::

## The heads are counted by the isotopes

How does the machine know that 877.42 has two charges? The peak has a row of smaller companions on its right, and they tell.

About one carbon atom in ninety is carbon-13, which is heavier by one neutron. Our peptide has 72 carbon atoms. A molecule in which all of them are carbon-12 is hardly more common than one with a single [[isotope]] of the heavy kind. Many have two. So the peptide makes a group of peaks, each one neutron apart.

A neutron more is about 1.003 more in mass, whatever the charge. But the chart shows mass *divided by* charge. With one charge the companions stand 1 apart. With two charges they stand 1/2 apart, and with three charges 1/3. @fig:f7-14-charges shows the three groups.

::: figure fig:f7-14-charges {fig=f7-14-charges width=1 alt="Three charts, each with a group of peaks that get smaller to the right. One proton: first peak at 1753.8, distance 1. Two protons: first peak at 877.4, distance 1/2. Three protons: first peak at 585.3, distance 1/3."}
The same peptide with one, two and three protons, calculated from its atoms. The three charts have the same scale along the bottom, so the distances can be compared.
:::

So the charge is one divided by the distance between neighbours. Peaks half a unit apart mean two charges, and the heads are counted.

::: example ex:f7-14-read-a-group (From a group of peaks to a mass)
A group stands at 619.31, 619.81 and 620.31. The first is the tallest.

*The charge.* The distance is $619.81 - 619.31 = 0.50$, so $z = 1/0.50 = 2$.

*The mass.* Turn the formula round: $M = z \times (m/z - 1.00728)$. This gives $2 \times (619.31 - 1.00728) = 1236.61$.

*What to keep.* First the distance, then the mass.
:::

::: check chk:f7-14-three-tenths
A group of peaks stands at 471.94, 472.27 and 472.61. What are the charge and the mass?
:::

## How exact is exact?

A bathroom scale that is wrong by one gram in 70 kilograms has an error of 14 parts in a million, or 14 ppm. The error of a mass spectrometer is written in the same way. For our peptide it was $0.0004/877.42 = 0.5$ ppm. The authors allowed the search 10 ppm, which is 0.018 at a mass of 1,753.

The mass is the first question to the book, and so a small error helps. Of all the pieces of the yeast proteins, 83 lie within 1 unit of our peptide. Within 10 ppm there are 6. A good scale throws out most of the wrong names before the search has begun.

But one of the six is NEANTNYNLLSATNSK, a piece of a yeast protein. It has 16 letters, as ours has, and it has the *same* atoms. Both have the mass 1752.8278. Not even a perfect weighing parts these two. We need more than one number for each peptide.

::: pitfall pit:f7-14-second-peak (The wrong first peak)
In a large peptide the first peak of the group is no longer the tallest, and in noise it can be missed. A program then takes the second one for the first, and the mass is wrong by one unit. A search with a narrow window then misses the right name, and it may find a wrong one. Many programs therefore try the neighbour too.
:::

## What to ask of a mass

*What is measured?* A place on an axis of $m/z$. *What is assumed?* A charge, read from the distance between the peaks, and that it comes from protons. *How does it fail?* A wrong charge, a wrong first peak, a scale that has drifted. *What should you ask to see?* The group of peaks, and a known substance in the same run that shows how well the scale was set.
