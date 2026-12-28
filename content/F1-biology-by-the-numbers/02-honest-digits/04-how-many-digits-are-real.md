---
title: How many digits are real
---

Take a ruler that is numbered in centimetres and has a mark at every millimetre, and measure a bean pod. Its end falls between the 7 and the 8, past the fourth millimetre mark after the 7 and about halfway to the fifth. You write \qty{7.4}{cm} if you stop at the marks, and \qty{7.45}{cm} if you also judge the gap. Look at what each digit is doing, in @fig:f1-02-ruler. The 7 is certain: the end is plainly past the line of 7 cm. The 4 is certain too: the end is past the fourth small mark and short of the fifth. But the last digit, the 5 in 7.45, you did not read on a mark; you judged it, by eye, in the gap between two millimetre marks. It is the one digit that is uncertain. And there the number stops. You cannot write \qty{7.453}{cm}: there is nothing on the ruler, and nothing in your eye, to fix a 3 in the third place. To write it would be to invent.

::: figure fig:f1-02-ruler {fig=f1-02-ruler width=0.9 alt="A ruler numbered in centimetres from 0 to 10, with a mark at every millimetre, and a bean pod lying along it from zero. The end of the pod is labelled seven point four five centimetres. Below, the stretch from 7 to 8 centimetres is drawn again about six times larger. A dashed line at the end of the pod falls past the fourth millimetre mark after the 7, about halfway to the fifth. Notes beside it say that the 7 and the 4 are read, and that the 5 is judged by eye."}
Reading a length to the limit of the ruler. The 7 (centimetres) and the 4 (millimetres) are read on marks and are certain; the final digit, the 5, is estimated in the gap between two millimetre marks; there are no digits after that. The digits a measurement is entitled to are called its significant figures.
:::

This gives the central idea of the chapter.

::: definition def:f1-02-significant-figures (Significant figures)
The **significant figures** of a measured number are the digits that carry real information about the value: all the digits that are certain, plus one final digit that is estimated. Zeros written only to place the decimal point, such as the leading zeros in \qty{0.004}{m}, do not count; they locate the number but tell you nothing new about it. The count of significant figures says how well the value is known: more figures, a tighter measurement.
:::

So \qty{7.45}{cm} has three significant figures, and \qty{7.4}{cm} has two. The reading \qty{0.0745}{m} is the same measurement in metres and still has three significant figures: the two zeros at its front only place the decimal point, they are not knowledge about the pod. Written in scientific notation the figures stand out plainly, with no zeros to argue about: $\qty{7.45e-2}{m}$, three figures, no more.

Scientific notation also rescues us from an old ambiguity. Write "300" and no one can tell how many of its digits you mean. Did you count exactly three hundred, or did you measure something and round it to the nearest hundred, so that anything from 250 to 350 would have been written "300" too? The bare number cannot say. In this book a plain 300 claims only its leading digit, one significant figure: it says "three hundreds, give or take". If you do know the value to three figures, to the nearest unit, you must say so, and scientific notation lets you: $\qty{3e2}{}$ is one figure, $\qty{3.0e2}{}$ is two, $\qty{3.00e2}{}$ is three. The trailing zeros after the point are not decoration; each one is a claim that you measured that place and found a zero.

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
