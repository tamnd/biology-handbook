---
title: How many digits are real
---

Take a ruler marked in millimetres and measure a seed. Its end falls between the 7 and the 8 of the centimetre mark, past the 4 mm line, a little short of the 5. You write \qty{7.4}{mm}, and perhaps \qty{7.45}{mm} if your eyes are good. Look at what each digit is doing, in @fig:f1-02-ruler. The 7 is certain: the end is plainly past the 7 mm line. The 4 is nearly certain: it is past the 4 line. But the last digit, the 5 in 7.45, you did not read; you guessed it, by eye, in the gap between two marks. It is the one digit that is uncertain. And there the number stops. You cannot write \qty{7.453}{mm}: there is nothing on the ruler, and nothing in your eye, to fix a 3 in the third place. To write it would be to invent.

::: figure fig:f1-02-ruler {fig=f1-02-ruler width=0.9 alt="A ruler marked in millimetres with a seed lying along it. The left end of the seed is at zero. The right end falls between the 7 and 8 millimetre marks, a little under halfway. Three call-outs point to the reading seven point four five millimetres: the 7 marked certain, the 4 marked certain, and the last 5 marked estimated by eye, with the digits beyond it crossed out as not real."}
Reading a length to the limit of the ruler. The digits up to the last mark are certain; the final digit is estimated in the gap between marks; there are no digits after that. The digits a measurement is entitled to are called its significant figures.
:::

This gives the central idea of the chapter.

::: definition def:f1-02-significant-figures (Significant figures)
The **significant figures** of a measured number are the digits that carry real information about the value: all the digits that are certain, plus one final digit that is estimated. Zeros written only to place the decimal point, such as the leading zeros in \qty{0.004}{m}, do not count; they locate the number but tell you nothing new about it. The count of significant figures says how well the value is known: more figures, a tighter measurement.
:::

So \qty{7.45}{mm} has three significant figures, and \qty{7.4}{mm} has two. The reading \qty{0.00745}{m} is the same measurement in metres and still has three significant figures: the three zeros after the point only move the decimal, they are not knowledge about the seed. Written in scientific notation the figures stand out plainly, with no zeros to argue about: $\qty{7.45e-3}{m}$, three figures, no more.

Scientific notation also rescues us from an old ambiguity. Write "300" and no one can tell how many of its digits you mean. Did you count exactly three hundred, or did you measure something and round it to the nearest hundred, so that anything from 250 to 350 would have been written "300" too? The bare number cannot say. In this book a plain 300 claims only its leading digit, one significant figure: it says "three hundreds, give or take". If you really know the value to three figures, to the nearest unit, you must say so, and scientific notation lets you: $\qty{3e2}{}$ is one figure, $\qty{3.0e2}{}$ is two, $\qty{3.00e2}{}$ is three. The trailing zeros after the point are not decoration; each one is a claim that you measured that place and found a zero.

The figures also govern arithmetic. When you combine measured numbers, the answer cannot be sharper than the roughest number that went into it. If you multiply a length known to two figures by one known to four, the answer deserves two figures, not four: the weakest input sets the precision, because a chain is no stronger than its weakest link. A calculator will happily hand you ten digits; nearly all of them are the calculator's, not the measurement's, and you must throw them away.

::: example ex:f1-02-round-the-product (The weakest link sets the digits)
A rectangular patch of pond skin is \qty{2.3}{mm} long, two figures, and \qty{1.52}{mm} wide, three figures. Its area, straight from the calculator, is
$$ 2.3 \times 1.52 = 3.496\ \mathrm{mm^2}. $$
But the length has only two figures, so the area deserves only two:
$$ \text{area} = \qty{3.5}{mm^2}. $$
The digits "96" at the end are born of the sharp 1.52 but strangled by the rough 2.3; they claim a knowledge the measurement does not have, so we drop them.
:::

Now return to the two counts of cells. The 2013 figure, 37.2 trillion, is written with three significant figures. For those three to be real, the count would have to be known to about one part in a hundred. It is not: as we saw, it rests on the red cells, counted from a drop of blood and a rough total blood volume, and is good to ten or twenty per cent at best. A number good to twenty per cent is known to one significant figure only. Its honest form is $3 \times 10^{13}$, thirty trillion: one digit, the one we trust, and the size. The "7.2" in 37.2 is not a measurement; it is the last, uncertain output of a long sum, dressed up to look like three solid digits. Writing it that way is the error this chapter is against. It is called false precision: more figures than the knowledge behind them.

The cure is not to refuse all the lost information but to put it where it belongs: not in extra digits, but in a range. That is @sec:a-range-not-a-point.

::: check chk:f1-02-count-figures
How many significant figures are in each of these: \qty{37.2}{}; \qty{30}{} written plainly; \qty{3.00e13}{}; \qty{0.0040}{m}?
:::

::: check chk:f1-02-round-it
You measure a cell at \qty{12}{\micro m} across, two figures, and a nucleus at \qty{5.8}{\micro m}, two figures. You want the ratio of cell to nucleus. The calculator says 2.0689655. How many figures should you keep, and what is the answer?
:::

::: check chk:f1-02-false-precision
A report gives the mass of a single bacterium as \qty{9.5}{pg}, but the method used can only tell masses apart to within a factor of two. How many of those figures are real, and how should the mass be written?
:::
