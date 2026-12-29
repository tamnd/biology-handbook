---
title: Solutions
---

## Are you ready?

::: answer chk:f6-10-ready
1. The species, the flipper length in mm and the body mass in g. `birds[0].mass` is the mass of the first bird in the slice.
2. The last part of a file may be written only when it is closed. If the disk is full, the error comes then.
3. A slice of birds, a list with one line for each row that was left out, and an error. Two rows have no flipper length and no body mass.
4. By how much the second value grows, on average, when the first one grows by one unit.
:::

## Check yourself

::: answer chk:f6-10-gentoo-place
$222 - 170 = 52$ and $52 / 65 = 0.8$. The way on the paper is $325 \times 0.8 = 260$, so the dot stands at $60 + 260 = 320$. The middle of the axis is step $(60 + 385) / 2 = 222.5$, so the dot is well to the right.
:::

::: answer chk:f6-10-fourth-colony
The centre is 10 units above `y` 95, and up means smaller: `cy` is 85. The line is `<circle cx="50" cy="85" r="4" fill="#B45309"/>`.
:::

::: answer chk:f6-10-what-is-missing
How much it has grown. "Growth" has no unit: it could be 15 mm, 15 cm, 15 leaves or 15 percent.
:::

::: answer chk:f6-10-count-the-triangles
124 lines for the Gentoo penguins, which is 123 birds and the mark of the legend, and 69 for the Chinstrap penguins. Together with the 152 Adelie lines this makes $345 = 342 + 3$.
:::

::: answer chk:f6-10-map-of-frogs
A reader who confuses red and green, and anybody who holds a grey copy. Repair: use one colour from light for few to dark for many.
:::

::: answer chk:f6-10-half-the-red
Whoever takes away the same amount again gets $162.1 - (215.5 - 162.1) = 108.7$. Whoever takes the same share again gets $162.1 \times 162.1 / 215.5 = 121.9$. The dye takes a share, so 121.9 is the better guess. Cup 3 holds twice the dye of cup 2, and the program read 123.3 in it.
:::

::: answer chk:f6-10-scale-bar
$100 / 3.9 = 25.6$, so the bar is about 26 mm long.
:::

::: answer chk:f6-10-recall
1. Work out its share of the way between the two ends, and go the same share on the paper.
2. In the top left corner. `y` grows downwards.
3. A line, ticks, numbers at the ticks, and words with the unit.
4. Because the marks of birds with the same two numbers lie on top of each other.
5. Not by the colour as the only sign, readable in grey, and enough contrast with the paper.
6. The eye compares the lengths of bars, and a length means an amount only when it begins at zero.
7. It has a fixed number of pixels, each with three numbers for red, green and blue. A vector graphic is a list of shapes.
8. A known input with a known answer. Here: the two ends of the axis and one value done by hand.
9. Two groups, or a single strange value, or how many birds there were.
:::

## Problems

::: answer exr:f6-10-place-by-hand
1\. At 40, 80, 140 and 240. 2. 40 mm. 3. At 200.
:::

::: solution exr:f6-10-place-by-hand
The way on the paper is $240 - 40 = 200$ steps for 50 mm, so 4 steps for each mm. The value 10 stands at $40 + 40 = 80$. Step 200 is $160$ steps from the start, and $160 / 4 = 40$ mm. On the upright axis 10 mm is still a fifth of the way, but the way begins at 240 and leads upwards: $240 - 40 = 200$.
:::

::: answer exr:f6-10-draw-the-lines
The circle with `cy` 5 is highest. The one with `cx` 38 loses 3 of its 10 units of width.
:::

::: solution exr:f6-10-draw-the-lines
A small `y` is high on the page, so the second circle is highest. The third circle reaches from $38 - 5 = 33$ to $38 + 5 = 43$. The paper ends at 40, so 3 of its 10 units lie outside.
:::

::: answer exr:f6-10-read-the-cloud
1\. A Gentoo. 2. Not a Gentoo; Adelie or Chinstrap stays open. 3. A Gentoo of about 6,300 g.
:::

::: solution exr:f6-10-read-the-cloud
At 220 mm there are only triangles. At 192 mm and 3,700 g circles and squares lie among each other. The highest triangle lies near 6,300 g. A printed picture gives a mass to about 50 g, so "6,287 g" would not be honest.
:::

::: answer exr:f6-10-fifteen-times
The numbers on the axis. The friend compared the lengths of the bars.
:::

::: solution exr:f6-10-fifteen-times
The tops of the bars stand at 3,700 g and 5,100 g, and $5100 / 3700 \approx 1.4$. A true sentence: "The mean Gentoo penguin weighs 1.4 times as much as the mean Adelie penguin."
:::

::: answer exr:f6-10-memory-of-a-photo
36 million bytes, about 1,000 times the SVG file, and one ninth is left in the JPEG file.
:::

::: solution exr:f6-10-memory-of-a-photo
There are $4000 \times 3000 = 12$ million pixels, and three bytes for each make 36 million. Divided by 34,340 this is about 1,050. The JPEG file has $4 / 36 = 1/9$ of the bytes. What was given up are small differences that the eye hardly notices.
:::

::: answer exr:f6-10-one-value-axis
0 divided by 0 gives `NaN`, and 9 divided by 0 gives `+Inf`. The function should return an error when both ends are equal.
:::

::: solution exr:f6-10-one-value-axis
Both ends are 181, so `hi-lo` is 0. For 181, `v-lo` is 0 as well, and 0 divided by 0 is `NaN`, "not a number". In the SVG file stands `cx="NaN"`. The browser that we tried gave no message and put the circle at `x` 0, at the left edge of the paper, where it looks like a measurement. When `hi == lo`, let the function return `fmt.Errorf("both ends of the axis are %g", lo)`. Better still, choose the ends yourself, with some room on both sides.
:::

::: answer exr:f6-10-missing-tick
Three times 0.1 is a bit more than 0.3 in the machine. Count with whole numbers.
:::

::: solution exr:f6-10-missing-tick
The type `float64` cannot hold 0.1 exactly. After three steps the box `v` holds 0.30000000000000004, and that is more than 0.3. The comparison with 0.35 brings the tick back, but each axis needs a new limit. Whole numbers are exact:

```go file=examples/F6/c10sol1/main.go region=repair
for i := range 4 {
    fmt.Printf("tick at %.1f\n", float64(i)/10)
}
```

This program was run and printed all four ticks, from 0.0 to 0.3.
:::

::: answer exr:f6-10-text-picture
1\. 9 and 10. 2. The low end of a class of 500 g and one star for each bird: a histogram on its side. 3. Yes, 123. 4. It counts the bird and never shows it.
:::

::: solution exr:f6-10-text-picture
The division of whole numbers leaves out the rest: 4,750 gives 9, and 5,000 gives 10. So 9 stands for all masses from 4,500 up to, but not with, 5,000 g. The sum is $1 + 15 + 40 + 34 + 29 + 4 = 123$. A bird of 6,600 g would be counted under 13, but the loop ends at 12, and nothing would say so. Let the loop run to the largest class that occurs.
:::

::: answer exr:f6-10-rule-for-green
1\. Too many. 2. Too few. 3. Too large an area.
:::

::: solution exr:f6-10-rule-for-green
The cloth has green pixels too: put the leaf on white paper. In the shadow all values fall to a quarter, and so do their differences. For the green of our leaf the raw difference between green and red is 15,420, and a quarter of it is 3,855. That is less than 6,000, so the rule leaves these pixels out. Take the picture again in even light. In the third case the leaf covers more pixels. Put a ruler into each picture.
:::

::: answer exr:f6-10-ruler-error
10 percent for the length, 21 percent for the area, which becomes about \qty{1634}{mm^2}. The share that was eaten stays right.
:::

::: solution exr:f6-10-ruler-error
$3.3 / 3.0 = 1.1$, so the length is 10 percent too large. The area of a pixel is the length times itself, and $1.1 \times 1.1 = 1.21$. Monday's leaf becomes $150 \times 3.3 \times 3.3 = 1633.5$ square millimetres in place of 1,350. Both days have the same error, and it cancels in the share $33 / 150 = 0.22$.
:::

::: answer exr:f6-10-beyond-the-line
14.9 spoons. The line was measured only up to 8 spoons. Dilute the cup and measure again.
:::

::: solution exr:f6-10-beyond-the-line
$(0.90 - 0.0008) / 0.0605 = 14.9$. The known cups end at 8, so the number lies outside all that we measured. Nobody knows whether the line still holds there: this is [[extrapolation]]. Mix one part of the cup with two parts of water. The absorbance should fall to about 0.30, in the middle of the line. Multiply the result by 3.
:::

::: answer exr:f6-10-shadow-on-one-side
By 0.097. The line becomes steeper. Choose the places of the cups by chance in each repeat.
:::

::: solution exr:f6-10-shadow-on-one-side
The red value stands under the fraction, so 0.8 times this value adds $-\log_{10} 0.8 = 0.097$ to the absorbance. That is as much as 1.6 spoons, because $0.097 / 0.0605 = 1.6$. The two strongest known cups go up and the three weak ones do not, so the line becomes steeper. Draw lots for the order of the six cups before each picture, and write the order down. Then a shadow adds spread instead of a bias. Better still: remove the shadow.
:::

::: answer exr:f6-10-strip-plot
342 marks and three lines, at 3,700.7, 3,733.1 and 5,076.0 g.
:::

::: hint exr:f6-10-strip-plot
A map from the species to the `x` of its column takes the place of the second axis. Copy `drawBirds` and change the line that works out `px`. For the small shift, `i%9` gives 0 to 8 for the number `i` of the bird, so `float64(i%9-4)*3` lies between -12 and 12. `meanBy` from Chapter 7 gives the three means.
:::

::: answer exr:f6-10-log-axis
A tenfold larger value adds one third of the way. The four numbers stand at 200, 150, 100 and 50.
:::

::: hint exr:f6-10-log-axis
Put $v = a$ and $v = b$ into the formula and use $\ln 1 = 0$. For the second part, write $\ln(10 v / a) = \ln 10 + \ln(v / a)$, so $s$ grows by $\ln 10 / \ln(b / a)$. Here $b / a = 1000$, and $\ln 10 / \ln 1000 = 1/3$. In Go only the share changes:

```go file=examples/F6/c10sol2/main.go region=place-log
func placeLog(v, lo, hi, from, to float64) float64 {
    share := math.Log(v/lo) / math.Log(hi/lo)
    return from + share*(to-from)
}
```

This function was run and gave the four places. Zero and numbers below zero have no logarithm, so they have no place on this axis.
:::

::: answer exr:f6-10-picture-of-your-own
There is no single right picture.
:::

::: hint exr:f6-10-picture-of-your-own
Begin with three rows of data that you made up, and work out one place by hand. Then read the real file. Show the picture to someone who has not seen the data. What they misread is your list of things to change.
:::
