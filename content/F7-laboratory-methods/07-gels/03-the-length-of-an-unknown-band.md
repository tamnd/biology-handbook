---
title: The length of an unknown band
---

A child stands at a door frame with pencil marks on it. The marks say 110, 120 and 130 cm. The child's head is between two of them, a little nearer to 130. You say "about 126", and you would not say "126.4". Reading a gel is the same, with one twist: the marks of a ladder are not evenly spaced.

## Equal steps for equal factors

Look at the ladder of @fig:f7-07-opening-plate again. From 2,000 to 1,000 base pairs the bands lie far apart, and from 1,000 to 500 about as far. The length was halved each time. So over the middle of a gel, equal distances stand for equal *factors*. This is what a logarithm does. Plot the logarithm of the length against the distance, and the middle of the ladder is nearly a straight line.

The line is a [[calibration-line]], as in Chapter 1. Its slope comes from the ladder in the same gel, by the [[least-squares]] of Volume F4. It must be made anew for each gel.

::: example ex:f7-07-read-the-band (One unknown band and its interval, with made-up numbers)
Five ladder bands of one gel stand at these distances from the wells.

| Base pairs | 3,000 | 2,000 | 1,500 | 1,000 | 500 |
| --- | --- | --- | --- | --- | --- |
| Distance (mm) | 25.0 | 31.0 | 36.0 | 42.5 | 53.0 |

*The line.* Least squares give $\log_{10} N = 4.165 - 0.02758\, d$, with $N$ for the number of base pairs and the distance $d$ in millimetres.

*The band.* It stands at 32.0 mm. So $\log_{10} N = 4.165 - 0.02758 \times 32.0 = 3.282$, and $N = 1916$.

*How sure is it?* A band is about a millimetre thick, so we read its middle to about 0.5 mm. The ladder bands miss their own line by up to 0.3 mm. Take the two together as 0.8 mm. On the line this is $0.02758 \times 0.8 = 0.0221$, a factor of 1.052.

*The interval* goes from $1916/1.052 = 1821$ to $1916 \times 1.052 = 2016$.

*What to keep.* The piece has about 1,920 base pairs, and between 1,820 and 2,020 is honest. A gel cannot tell 1,900 from 1,950.
:::

Check it in a second way, with the two neighbours only. From 2,000 to 1,500 the way is 5 mm, so one millimetre is a factor of 1.059. One millimetre below 2,000 stands $2000/1.059 = 1889$. This agrees within the interval.

@fig:f7-07-ladder-line shows the same reading as a picture. Notice that the error of the distance becomes an error in *percent*. One millimetre costs about 6.6 percent anywhere on the straight part. That is 33 base pairs at 500, and 200 at 3,000.

::: figure fig:f7-07-ladder-line {fig=f7-07-ladder-line width=1 alt="A chart of the length in base pairs, on a scale with equal steps for equal factors, against the distance in millimetres. Seven ladder points fall from 10,000 at 13.5 millimetres to 500 at 53. A straight line runs through the five points from 3,000 to 500. The points at 5,000 and 10,000 lie above its dashed continuation, where the grey curve bends up. A shaded strip at 32 millimetres leads to a narrow range of lengths around 1,920."}
The ladder of the example. Points: ladder bands. Black: the line through five of them. Grey: the rule by which the program made the gel. Red brown: the unknown band with its interval.
:::

::: check chk:f7-07-read-another
A band of the same gel stands at 47.0 mm. Which length does the line give, and what is the interval with 0.8 mm?
:::

## Where the line bends

Now try the line on a band that you know. The ladder band of 10,000 base pairs stands at 13.5 mm. The line gives $10^{4.165 - 0.02758 \times 13.5} = 6200$, far too little. At the top of the gel the line is wrong.

Remember why the net sorts at all: a long thread has more hooks for its length than a short one. But a thread that is long enough is drawn out by the field and goes through the net head first, like a snake. From then on each further stretch adds its own pull and its own drag, as in open water. All long pieces move at almost one speed. On our made-up gel everything from 10,000 to 48,500 base pairs stands within 4 mm.

Real gels do the same. Curves that fit DNA from 200 to 48,500 base pairs are smooth and level off for long pieces [@vanwinkle2002]. Edwin Southern found in 1979 that the length against *one over the distance* gives a straighter line than the logarithm [@southern1979]. Volume G2 uses this rule. It moves the bend and does not remove it.

So three rules hold for a reader. Read an unknown only between two ladder bands. Read it from its neighbours when it stands where the ladder bends. And give the interval that belongs to that place: between 10,000 and 5,000 one millimetre is 13 percent.

::: pitfall pit:f7-07-longer-than-the-ladder (Above the highest mark)
A band above the top band of the ladder has no length from this gel. "More than 10,000" is all that can be said. The same holds below the lowest band.
:::

## One ring, three bands

Yeast and bacteria often carry small rings of DNA of a few thousand base pairs, called plasmids. A ring has the same number of base pairs in each copy. It may still give three bands, as @fig:f7-07-three-shapes shows.

In the cell the ring is wound up on itself, like the cord of an old telephone. This shape is slim and compact, and it slips through the net fast. If one of the two strands gets a break, the tension runs out, and the ring opens to a wide loop. It catches on many fibres and stays behind. If both strands break at one place, the ring becomes a straight piece. That piece stands where the ladder says, because the ladder is made of straight pieces too.

::: figure fig:f7-07-three-shapes {fig=f7-07-three-shapes width=1 alt="Left, a dark gel with four lanes. The size ladder has seven bands. The lane of whole rings has two bands, a weak upper and a strong lower one. The next lane has three bands: the same two and one between them. The lane where all rings are cut once has only this middle band. Lines lead from the three bands to three drawings: an open ring at the top, a straight piece in the middle, and a ring wound up on itself at the bottom."}
One ring of 4,000 base pairs, an example with made-up numbers. The wound-up ring stands near 2,300 on the ladder, and the open ring near 6,500. Both readings are wrong as lengths, because the ladder is made of straight pieces.
:::

This answers the second prediction: up to three bands. The order in the figure is the usual one. It is not a law, for the gel and the field can change the gaps. In a strong field a large open ring may not even enter the gel, because it hangs on the free end of a fibre like a ring on a hook [@levenezimm1987].

What control tells three shapes from three lengths? Cut every ring once at the same place, with a protein that cuts at one short sequence. Three shapes of one ring become one band, at the true length. Three rings of different length stay three bands.

::: check chk:f7-07-two-bands-ring
A tube shows two bands, which read 2,300 and 6,500. After one cut there is a single band at 4,000. How many kinds of DNA are in the tube, and why did the author need the cut lane?
:::

## What to ask of a DNA gel

*What is measured?* The place and the light of a stain. *What must be assumed?* That the unknown is a straight piece, runs in the same salt as the ladder, and stands where the ladder is nearly a line. *How does it fail?* By bends, rings, a smile, too much DNA in a lane, or two pieces of one length in one band. *What should a reader ask to see?* The whole gel, a ladder with its numbers, a blank, and a sample whose length is known.
