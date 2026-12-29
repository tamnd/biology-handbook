---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-02-one-number-more {level=1 kind=computation}
In the DNA of an animal 22 percent of the bases are G.

1. Give the shares of C, A and T.
2. What is its GC share?
3. How many pairs are G-C in a piece of 5,000 pairs?
:::

::: exercise exr:g2-02-three-tubes {level=1 kind=context}
Three tubes hold nucleic acid with these amounts, in percent with an error of 1.

| Tube | A | T | G | C |
| --- | --- | --- | --- | --- |
| 1 | 30 | 30 | 20 | 20 |
| 2 | 25 | 25 | 25 | 25 |
| 3 | 33 | 25 | 24 | 18 |

1. Which tube cannot hold DNA with two strands?
2. A friend says that tube 2 supports the idea of a repeated group of four. Is this right?
3. Is it certain from tube 1 that its DNA has two strands?
:::

::: exercise exr:g2-02-dry-fibre {level=1 kind=computation}
In drier air the fibre goes into the A form. Its pitch is \qty{2.8}{nm}, with 11 pairs in a turn [@franklin1953].

1. How high is the step along the axis, and by how many degrees does a pair turn against the one below?
2. A thread of the B form is \qty{10.0}{cm} long. How long is it after drying?
:::

::: exercise exr:g2-02-write-partners {level=1 kind=computation}
Write the partner from 5' to 3'. Which one is its own partner?

1. 5'-ATGGCACGT-3'
2. 5'-CCGTTAAG-3'
3. 5'-TGCGCA-3'
:::

::: exercise exr:g2-02-a-third-bond-for-a {level=2 kind=context}
2-Aminoadenine is adenine with one amino group more. Its edge reads: gives, takes, gives.

1. With which of the four bases does it pair, and with how many hydrogen bonds?
2. In a piece of DNA each A is replaced by it. What do you expect for the melting temperature?
3. What would a protein now find in the minor groove of such a pair?
:::

::: exercise exr:g2-02-count-the-lines {level=2 kind=derivation}
Two equal chains lie on one axis, and the second is moved up by the share $f$ of the pitch. On line $m$ the strength of the marks is then multiplied by $\cos^2(\pi m f)$, compared with chains that are not moved.

1. Show that line 4 vanishes for $f = 3/8$.
2. Calculate the factor for lines 1, 2, 3 and 5.
3. For which other line up to 12 is the factor zero?
4. Can $f = 3/8$ and $f = 5/8$ be told apart in this way?
:::

::: exercise exr:g2-02-two-chains-or-three {level=2 kind=estimation}
Take DNA in a wet fibre as a pile of cylinders with a radius of \qty{1.0}{nm}. A fibre has a density of about 1.6 grams in a cubic centimetre. One nucleotide with its sodium has a molar mass of about 331 grams in a mole.

1. Calculate the volume of one turn, \qty{3.4}{nm} high, and the molar mass of such a cylinder.
2. How many nucleotides would this be, if the cylinder held nothing but DNA?
3. How many are there in a turn with two chains, and with three?
4. What would you have to know to decide between them?
:::

::: exercise exr:g2-02-uneven-steps {level=2 kind=data data=b-dna-dodecamer}
The eleven steps of the crystal 1BNA: how far each pair is turned against the one before, and how much higher it lies.

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Turn (degrees) | 39.4 | 38.0 | 27.6 | 36.4 | 37.3 | 32.1 | 35.8 | 40.7 | 30.3 | 40.1 | 36.6 |
| Rise (nm) | 0.298 | 0.289 | 0.407 | 0.306 | 0.335 | 0.326 | 0.335 | 0.302 | 0.407 | 0.297 | 0.377 |

1. Calculate the mean turn and the number of pairs in a turn.
2. Calculate the mean rise.
3. Draw the turn against the rise as eleven dots. What do you see?
4. @sec:grooves-that-proteins-can-read gives 10.1 pairs in a turn. Why can two fair calculations differ?
:::

::: exercise exr:g2-02-their-own-partners {level=2 kind=derivation}
Some sequences are their own partners.

1. Show that no sequence with an odd number of bases can be one.
2. Show that there are $4^{n/2}$ of them for each even length $n$.
3. How many are there of length 6? In random text, which share of all places starts one?
:::

::: exercise exr:g2-02-five-pairs-of-a-and-t {level=2 kind=computation}
A flat, bent molecule fits into the minor groove over five pairs, if each of them is A-T or T-A. It cannot tell the two apart.

1. How many of the sequences of five pairs does it accept, and which share is this?
2. How many places are expected in a random genome of $4.6 \times 10^6$ pairs?
3. Why could a protein in the major groove be more choosy?
:::

::: exercise exr:g2-02-read-a-curve {level=2 kind=data}
A made-up DNA is warmed in the common solution of @ex:g2-02-melting-temperature.

| Temperature (°C) | 80 | 82 | 84 | 86 | 88 | 90 | 92 | 94 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Absorbance | 1.00 | 1.01 | 1.05 | 1.14 | 1.26 | 1.35 | 1.39 | 1.40 |

1. Find the melting temperature.
2. What is its GC share?
3. The rise of a second DNA is spread over 20 degrees. What could this tell you?
:::

::: exercise exr:g2-02-less-and-less-salt {level=2 kind=estimation}
DNA of *E. coli* melts at \qty{70.5}{°C}, \qty{87.3}{°C} and \qty{98.8}{°C} with 0.01, 0.10 and 1.0 moles of potassium chloride in a litre [@marmur1962].

1. How many degrees does each factor of ten bring?
2. Estimate the melting temperature with 0.001 moles in a litre.
3. A student keeps DNA in pure water in a warm room. What may happen?
:::

::: exercise exr:g2-02-a-ring-with-too-few-turns {level=2 kind=computation}
A closed ring of DNA has 5,200 pairs. Both strands are whole rings, and one winds round the other.

1. How many turns has it in water, with 10.4 pairs to a turn?
2. In another solution the helix prefers 10.0 pairs to a turn. How many turns would it like to have?
3. Why can the ring not change its number of turns? What can it do instead?
:::

::: exercise exr:g2-02-address-on-two-strands {level=2 kind=derivation}
A genome has $G$ pairs, and a sequence of $n$ bases may stand on either strand.

1. Show that a given sequence is expected about $2G/4^n$ times in random text.
2. Find the smallest $n$ for which this is less than 1, for people and for *Escherichia coli*.
3. How many times longer must an address be, if the genome is 4 times larger?
:::

::: exercise exr:g2-02-two-species-in-a-tube {level=3 kind=context}
You have pure DNA of two species of birds. You can heat, cool and measure absorbance, and you can mark one DNA with a label.

1. Plan an experiment that shows whether strands of the two species pair with each other.
2. What do you expect for the melting temperature of a helix with one strand from each species?
3. Name two controls.
4. How could you use the result to say which of three birds are closest relatives?
:::
