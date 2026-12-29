---
title: What 260 and 280 tell
---

A drop of clear liquid sits on a small instrument, and the display says: 260/280 = 1.8. In many laboratories a person nods at this number, writes "pure DNA" and goes on. What has the instrument seen?

## Two hills

The bases of DNA are rings, and they take up ultraviolet light most strongly near \qty{260}{nm}. The rings of tryptophan and tyrosine have their hill near 280. @fig:f7-08-dna-and-protein draws both for the same mass. Two facts stand out. The hills overlap, so each substance also absorbs at the other's wavelength. And DNA is far higher: gram for gram it takes about eight times as much at 260 as lysozyme, a protein with many rings, takes at 280.

::: figure fig:f7-08-dna-and-protein {fig=f7-08-dna-and-protein width=1 alt="Two charts. In a, absorption for each gram against the wavelength from 240 to 320 nanometres. The curve of DNA has its hill of about 20 near 264. The curve of protein is low, with a flat hill of 2.6 near 280. In b, the ratio 260 to 280 against the share of protein. A curve stays above 1.6 up to 75 percent of protein and then falls steeply to 0.57 at 100 percent. Nine measured points lie near it."}
(a) The absorption of one gram in a litre over \qty{1}{cm}, added up from published spectra [@dixon2005]. DNA is the sum of its four free bases, set to 20 at 260 nm. The published curve of cytosine does not fit the peak of 6,100 that its own file names, so it was scaled to that peak first. The protein is lysozyme, the sum of its ringed side chains. (b) The ratio for mixtures. The curve is calculated from the coefficients in the text [@held2001]. The points were measured on mixtures of salmon DNA and cattle albumin [@thermo2021].
:::

The ratio is the absorbance at 260 nm divided by that at 280 nm. For pure DNA it is about 1.8 to 2.0, and for most proteins about 0.6. So a low ratio says: something else is in here, and it absorbs at 280. The mistake is to read this backwards.

::: example ex:f7-08-ratio (Half of the mass is protein, and the ratio hardly moves)
At \qty{1}{g/L} and \qty{1}{cm}, a nucleic acid gives 20 at 260 nm and 10 at 280 nm. A usual protein gives 0.57 and 1.00 [@held2001]. Now mix equal masses of the two.

*Pure nucleic acid:* the ratio is $20/10 = 2.00$.

*Half and half:*
$$ \frac{0.5 \times 20 + 0.5 \times 0.57}{0.5 \times 10 + 0.5 \times 1.00} = \frac{10.29}{5.50} = 1.87. $$

A sample that is half protein still shows 1.87.
:::

::: evidence ev:f7-08-nine-mixtures (Does the ratio show protein in DNA?)
*Question.* How much protein must be in a sample of DNA before the ratio shows it?

*Method.* A maker of instruments mixed salmon DNA with albumin from cattle blood in nine known shares and read each mixture five times [@thermo2021].

*Control.* The true shares were known, and DNA with no protein was one of the nine.

*Result.* DNA by itself gave 1.94. With 43 percent of protein the ratio was 1.89, with 60 percent 1.84, and with 83 percent still 1.60. It fell to 0.89 only at 98 percent.

*Rules out.* That a ratio of 1.8 means almost pure DNA.

*Open.* This is a test by a company with one DNA and one protein. A protein with another share of rings gives another curve.
:::

The history tells why. In 1942 Otto Warburg and Walter Christian used the two wavelengths while they purified the enzyme enolase. They asked how much nucleic acid was left in their *protein* [@held2001]. In that direction the ratio is sharp: a trace of DNA in a protein raises it at once, as the steep right end of the curve shows. Today the same ratio is used at the flat left end, where it hardly moves.

## What the ratio does not know

The ratio is one number for a whole curve. It hardly tells RNA from DNA, and it does not see whether the DNA is whole or in pieces. Table salt and sugar do not absorb here, so it is blind to them. And a cloudy tube scatters at both wavelengths.

A careful report shows the whole curve from 220 to 340 nm. DNA has one smooth hill. At 320 nm neither DNA nor protein absorbs, so the curve must come down to the blank. When it does not, the tube is cloudy or the glass is dirty. When the question is *how much DNA*, a dye that lights up on DNA gives a surer answer. That needs the idea of the next section.

::: check chk:f7-08-curve-at-320
A sample gives 0.60 at 260 nm, 0.40 at 280 nm and 0.20 at 320 nm. What is the ratio as the instrument prints it, and what is it when you take away the background that 320 nm shows?
:::
