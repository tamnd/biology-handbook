---
title: A line of known samples
---

A kitchen scale with worn-off numbers is no use. But set a packet of 500 grams of sugar on it, scratch a mark where the needle stands, and do the same with one of 1,000 grams. Now an unknown bag of apples can be read off between the marks.

## Five lanes with known amounts

Do the same with the grey band. Into five lanes goes pure protein X, of which you know the amount. Here is what a made-up blot shows.

| Known amount (ng) | 10 | 20 | 40 | 60 | 80 |
| --- | --- | --- | --- | --- | --- |
| Band | 52 | 107 | 201 | 309 | 401 |

Put the amounts on the horizontal axis and the bands on the vertical one. The points lie close to a straight line. Chapter 14 of Volume F4 told how to find the best one by [[least-squares|least squares]]. Here it is
$$ \text{band} = 4.26 + 4.99 \times \text{amount}. $$

The slope says that each nanogram brings about 5 band units. The line meets the vertical axis at 4.26, near what an empty lane gives.

::: definition def:f7-01-calibration-line (Calibration line) {lean="none: the name of a tool of measurement"}
A **calibration line** is the line, or the curve, that joins the signal of a method to the amount of a substance. It is found with samples of known amount that go through the same steps as the unknown ones.
:::

The last part of the sentence carries the weight: *the same steps*, on the same gel, on the same day. Pure protein in clean water may give a stronger band than the same amount in a yeast extract, where a crowd of other proteins lies in the same lane. So careful people add the known amounts to an extract of yeast without the gene *HSP104*.

## Read an unknown from the line

Now use the line the other way round. Go from the band on the left across to the line, and then down. @fig:f7-01-calibration-line (a) shows it for the first cool and the first warm culture.

::: figure fig:f7-01-calibration-line {fig=f7-01-calibration-line width=1 alt="Panel a: band units against nanograms of protein X, with five known samples on a rising straight line. Dashed paths go from a band of 100 to the line and down to 19 nanograms, and from 297 to 59 nanograms. A thick bar at each foot shows the interval of about 3 nanograms to each side. Panel b: ten blanks between 1 and 7 band units, a dashed line at 7.0, the limit of the blank, and a solid line at 10.0, the limit of detection."}
(a) Five known samples, their line, and two unknown bands read back from it. The thick bars on the lower axis are the 95 percent intervals. (b) Ten blanks, the limit of the blank (dashed) and the limit of detection (solid). Example with made-up numbers.
:::

::: example ex:f7-01-read-back (Two bands become nanograms)
*Example with made-up numbers.* The first cool culture has a band of 100. Take off what the empty lane gives, and divide by the slope:
$$ (100 - 4.26)/4.99 = 19.2 $$
nanograms. The first warm culture has a band of 297:
$$ (297 - 4.26)/4.99 = 58.7. $$

*Compare.* The ratio of the bands is $297/100 = 2.97$. The ratio of the amounts is $58.7/19.2 = 3.06$. The grey of the empty lane is no longer in it. For a band of 20 that would change much.
:::

## The number has an interval

The five points do not lie exactly on the line. They miss it by 2 to 5 band units, and the standard deviation of these misses is $s = 4.3$. An unknown band will miss the line as well. So the amount that you read back is a range.

How wide is it? A miss of 4.3 band units, with a slope of 5 units in a nanogram, is $4.3/4.99 = 0.86$ nanograms. This is about one standard deviation of a value read back. Five points are few, and two of them were used up by the line, so the factor for a [[confidence-interval]] of 95 percent is not 2 but 3.18. That gives $3.18 \times 0.86 = 2.7$ nanograms to each side. The full formula also counts that the line itself is a little uncertain [@harvey2021]. It gives 3.2 and 3.1 nanograms for our two bands.

So the answer is: 19 nanograms, from 16 to 22, and 59 nanograms, from 56 to 62.

More readings of the unknown and more known samples make the interval shorter. Choose them so that the unknown falls in their middle, where a line is surest.

## How little can you see?

Load a lane with no protein X at all. Does the camera say zero? No. It counts the grain of the sheet and the noise of its own chip. Ten such blanks, made up again, give 3, 6, 2, 5, 4, 7, 3, 5, 1 and 4. The mean is 4.0 and the standard deviation 1.83.

So a band of 6 may be a trace of protein, or nothing. You need a limit that makes both kinds of mistake rare.

First, *nothing should seldom look like something.* Go up from the mean of the blanks by 1.645 standard deviations. If the blanks spread like a bell curve, only 5 in 100 lie above this. This is the limit of the blank [@armbrusterpry2008].

Second, *something should seldom look like nothing.* Take a sample whose true signal sits at the limit of the blank. Half of its readings fall below, and you would miss it half of the time. So the true signal must lie higher by another 1.645 standard deviations. Then only 5 in 100 of its readings fall below the first limit.

::: definition def:f7-01-limit-of-detection (Limit of detection) {lean="none: a rule of measurement with chosen chances of error"}
The **limit of detection** of a method is the smallest amount whose signal can be told from that of a blank, with a small and stated chance of a mistake in both directions.
:::

::: example ex:f7-01-limit-from-blanks (The limit from ten blanks)
*Example with made-up numbers.* The blanks have the mean 4.0 and the standard deviation 1.83. Let a weak sample spread as much as a blank.

Limit of the blank: $4.0 + 1.645 \times 1.83 = 7.0$ band units.

Limit of detection: $7.0 + 1.645 \times 1.83 = 10.0$ band units.

The line turns this into an amount: $(10.0 - 4.26)/4.99 = 1.15$ nanograms.

*What to write.* For a lane with a band of 6 you do not write "0". You write "not detected, the limit is about 1.2 ng". The next reader then knows that 1 ng may have been there.
:::

Another common rule is the mean of the blanks plus three standard deviations, here $4.0 + 3 \times 1.83 = 9.5$. So ask which rule was used, and how many blanks. Ten are few: a guide for clinical laboratories asks for about 60 when a limit is set up [@armbrusterpry2008].

## Outside the known samples you guess

A third culture gives a band of 560. The line says $(560 - 4.26)/4.99 = 111$ nanograms. Would you write that down?

The highest known sample has 80 nanograms. Up to there you have tested the line. Beyond it you have a ruler with no marks. Volume F4 called this [[extrapolation]]. @fig:f7-01-outside-the-line shows what may be waiting. A signal can run out of dye or out of white in the picture. Then twice the protein gives only a little more grey.

::: figure fig:f7-01-outside-the-line {fig=f7-01-outside-the-line width=1 alt="Band units against nanograms of protein X. A shaded field from 10 to 80 nanograms holds the known samples on a straight line, which goes on beyond it as a dashed line to 1,000 units. The true signal bends away below: about 520 at 120 nanograms, 560 at 160 and 575 at 200. A band of 560 is read as 111 nanograms from the dashed line, and in truth 160 are there."}
Why a value outside the known samples is a guess. In the shaded field the line has been tested. Beyond it the band fills up and the signal flattens. The dashed line does not know this, and it reads 111 nanograms where there are 160. Example with made-up numbers.
:::

Is this a rare trouble? In one test the grey followed the amount only up to about a microgram of extract or less. And of more than a hundred papers from 2005 to 2017 only one showed that it had made such a test [@butler2019]. Dividing by a loading control does not save the ratio, for the control is often the strongest band on the sheet and fills up first.

The lower end is no safer.

::: evidence ev:f7-01-line-too-high (What happens to rare proteins when all known samples are abundant?)
*Question.* In 2011 a team gave the number of molecules in a mouse cell for thousands of proteins at once, with [[mass-spectrometry]] [@schwanhausser2011]. Was the scale right?

*Method.* The scale came from 20 proteins that had been added in known amounts. Another team compared the answers with 61 single measurements that had been published [@li2014abundance].

*Control.* The 61 single measurements do not share the line of the 20.

*Result.* All 20 known proteins were abundant, with more than 800,000 molecules in a cell. That is the top 11 percent. For the rest the line had been drawn on. The 61 single measurements were about 16 times higher in the mean than the first answers, and the gap was largest for the rarest proteins.

*Rules out.* That a line which fits its 20 known samples well must also hold for amounts far below them.

*Open.* How large the true numbers are. The first team corrected its scale in 2013, and the middle protein rose from 16,000 to 50,000 molecules in a cell [@schwanhausser2013]. The second team got 170,000 and called its own numbers tentative.
:::

Nobody in this story was careless. The fit speaks only for the stretch between the first known sample and the last.

What do you do with a band of 560? Take a fifth of the sample and run it again. The band falls into the shaded field, and you multiply by five. Such a [[dilution]] brings the unknown to the ruler.

::: check chk:f7-01-read-two-more
Use the line of this section. (a) The second cool culture has a band of 84. How many nanograms is that? (b) A lane shows a band of 8. What do you write? (c) A lane shows a band of 640. What do you do?
:::

