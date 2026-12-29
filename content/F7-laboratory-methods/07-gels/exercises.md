---
title: Exercises
---

One star means a short problem, and three stars mean a small project. All gels and bands here are examples with made-up numbers, unless a source is named.

::: exercise exr:f7-07-order-of-four {level=1 kind=context}
Four straight pieces of DNA have 800, 200, 3,000 and 50 base pairs.

1. In which order do they stand on a gel after a run, from the wells down?
2. In which order do they stand after a run in salt water with no gel? Which one may be a little out of line?
3. What happens when the run in the gel goes on for a whole day?
:::

::: exercise exr:f7-07-half-an-hour {level=1 kind=computation}
The field is 8 volts for each centimetre, and the run in open salt water takes 30 minutes. Use the mobility of @sec:a-race-through-jelly. How far does a piece of 1,000 base pairs come, and how far one of 10,000?
:::

::: exercise exr:f7-07-which-lane {level=1 kind=context}
Name the lane that answers each doubt.

1. "Perhaps the water already held DNA."
2. "Perhaps this method can never show a piece as long as the gene."
3. "Perhaps the band is at 1,900 in this gel and the gel is wrong."
4. "Perhaps lane 5 got twice as much protein as lane 4."
:::

::: exercise exr:f7-07-blank-with-a-band {level=1 kind=context}
In a gel like that of @fig:f7-07-opening-plate the blank shows a weak band at 1,900. The samples A, B and C show strong bands there.

1. What may the band in the blank come from?
2. Is it enough to write "the band in the blank is much weaker"?
3. What would you repeat first?
:::

::: exercise exr:f7-07-cut-twice {level=1 kind=computation}
A ring of 5,000 base pairs is cut completely at two places. One piece has 3,200 base pairs.

1. Which bands do you expect, and how do their brightnesses compare?
2. The gel shows one band, at 2,500. Where are the two cuts?
:::

::: exercise exr:f7-07-band-at-45 {level=2 kind=data}
Use the line of @ex:f7-07-read-the-band.

1. A band stands at 45.0 mm. Which length does the line give, and which interval with 0.8 mm?
2. Your plan expected 870 base pairs, and a rival plan 760. What do you say about each?
3. How could you make the interval half as wide?
:::

::: exercise exr:f7-07-above-the-line {level=2 kind=data}
In the same gel a band stands at 15.0 mm. The ladder has 10,000 at 13.5 mm and 5,000 at 19.0 mm.

1. What does the line of the example give?
2. Why should you not report it?
3. Read the band between its two neighbours, with equal steps for equal factors. What do you report?
:::

::: exercise exr:f7-07-protein-line {level=2 kind=computation}
On an SDS gel the ladder band of 100,000 stands at 14 mm and the one of 10,000 at 60 mm. Between them the logarithm of the mass falls evenly.

1. A band stands at 34 mm. Which mass does the gel give?
2. Where do you expect a chain of 102,000, and where one of 44,700?
3. The sequence of the protein at 34 mm has a mass of 26,500, and 28 of 100 residues are acids. What do you conclude?
:::

::: exercise exr:f7-07-kitchen-table {level=2 kind=data}
Simulated data, no one has done @lab:f7-07-volts-and-minutes yet with our kit. The numbers are the distances of a blue dye in millimetres.

| Box | Minutes | Lanes 1 to 5 |
| --- | --- | --- |
| 9 V | 30 | 3.9, 4.3, 4.0, 4.4, 4.1 |
| 9 V | 60 | 8.0, 8.5, 8.1, 8.7, 8.2 |
| 18 V | 30 | 8.1, 8.6, 8.0, 8.8, 8.3 |
| 18 V | 60 | 15.4, 16.3, 15.6, 16.6, 15.9 |

1. Calculate the four means.
2. By what factor does the distance grow when the time doubles, and when the voltage doubles?
3. In the box with no battery each spot got wider on all sides, and its middle stayed. What does this rule out?
4. How many separate runs stand behind the ratio for the voltage?
:::

::: exercise exr:f7-07-smear-plan {level=2 kind=context}
A protein of yeast gives a smear between 70,000 and 90,000. Its sequence says 52,000. Plan one gel of at most six lanes that shows whether sugars cause the smear. Say what each lane contains and what it would look like if sugars are the cause, and if they are not.
:::

::: exercise exr:f7-07-judge-a-strip {level=2 kind=context}
A paper shows a narrow strip cut from a protein gel, with two bands side by side, "normal" and "without the gene". The left one is dark, and the right one is missing. The legend reads: "Protein P is lost in the strain (n = 3)."

1. What was measured?
2. Name two things in the strip that support the claim or could do so.
3. Name three things that you miss.
4. What may "n = 3" mean?
:::

::: exercise exr:f7-07-bend-from-the-rule {level=3 kind=derivation}
The program behind @fig:f7-07-ladder-line uses the form found by Van Winkle and co-workers for real gels [@vanwinkle2002], with constants that we chose:
$$ \frac{1}{d} = \frac{1}{72} + \frac{1}{11}\left(1 - e^{-N/9000}\right). $$
Here $d$ is the distance in millimetres and $N$ the number of base pairs.

1. Calculate $d$ for 1,000, 3,000 and 48,500 base pairs.
2. Which distance does no piece fall short of, however long it is? Where would the shortest pieces stand?
3. For $N$ much smaller than 9,000 use $1 - e^{-x} \approx x$. Show that $1/d$ is then a straight line in $N$. This is Southern's rule.
4. By how much does the rule of part 3 miss at 3,000 base pairs?
:::

::: exercise exr:f7-07-design-the-gel {level=3 kind=context}
A friend claims: "In my new yeast strain protein P is shorter, because the end of its gene is missing." P has 700 residues in normal yeast and should have 500 in the new strain. Take 112 g/mol for each residue.

1. Which masses do you expect?
2. Plan a DNA gel and a protein gel. List the lanes of each, with the doubt that each lane answers.
3. How many cultures do you grow, and what do you do with the order of the lanes?
4. Write the strongest sentence that the two gels could support, and one that they could not.
:::

::: exercise exr:f7-07-a-smile-corrected {level=3 kind=data}
A gel has the same ladder at its left edge (lane 1) and in the middle (lane 5). The band of 1,000 base pairs stands at 42.0 mm in lane 1 and at 43.6 mm in lane 5. The band of 1,500 stands at 35.4 and 36.8 mm. A sample in lane 3 has its band at 40.0 mm.

1. Read the sample from the ladder in lane 1 only, and then from the ladder in lane 5 only.
2. Suppose the smile follows a parabola with its middle at lane 5. How large is the shift in lane 3, as a part of the shift between lanes 1 and 5?
3. Build a ladder for lane 3 and read the sample again.
4. How large is the error of the first reading, in percent?
:::

::: exercise exr:f7-07-read-a-real-one {level=3 kind=data}
Find a free paper with a DNA gel or an SDS gel of a harmless organism, such as yeast, a worm or a plant. Good places are the open journals of Volume F4, Chapter 16.

1. Answer the six questions at the end of @sec:lane-by-lane, one line each.
2. Read one band from the ladder in the picture with a ruler, with an interval.
3. Compare your reading with the sentence in the text. Name the control that is there and the one you would ask for.
4. Is the whole gel shown in a supplement? What do you see there that the figure leaves out?
:::
