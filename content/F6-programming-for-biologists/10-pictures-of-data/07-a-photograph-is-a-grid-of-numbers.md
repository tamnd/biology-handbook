---
title: A photograph is a grid of numbers
---

A caterpillar lives on a leaf on your windowsill. You take a photograph on Monday and another one on Thursday. The leaf has a new bite at its edge and two holes. How much did the caterpillar eat? You could lay squared paper over the leaf and count squares. A photograph is squared paper already.

Enlarge a photograph far enough, and you see small squares, each with one colour. Such a square is called a pixel, a word made from "picture element". Each pixel holds three numbers, the amounts of red, green and blue, as in @fig:f6-10-photo-grid.

::: figure fig:f6-10-photo-grid {fig=f6-10-photo-grid width=1 alt="Three pictures. First, a green leaf on pale paper, made of 24 by 14 small squares, with a bite at its upper edge and two holes; a frame marks a small part. Second, this part enlarged, four by three squares in green, light green and paper. Third, one green square with its numbers, red 64, green 124, blue 54. Under the first picture, x runs to the right and y runs down."}
Thursday's leaf is made up: 24 pixels wide and 14 high, so that you can count them. A photograph from a phone has millions.
:::

Go has the package `image` for this. The function `openPicture` in `examples/F6/c10leaf` opens a file with it and gives a value of the type `image.Image`. We can ask this value for the colour at a place. Here are three pixels of Monday's leaf: a corner of the paper, the green of the leaf, and one of its veins.

```go file=examples/F6/c10leaf/pixel/main.go region=look
for _, at := range []image.Point{{0, 0}, {9, 4}, {9, 6}} {
    r, g, b, _ := picture.At(at.X, at.Y).RGBA()
    fmt.Println(at, "raw", r, g, b, "or", r/257, g/257, b/257)
}
```

```text file=examples/F6/c10leaf/session.txt region=pixel
$ go run ./pixel
size: (24,14)
(0,0) raw 59110 58853 57054 or 230 229 222
(9,4) raw 16448 31868 13878 or 64 124 54
(9,6) raw 36237 46517 25957 or 141 181 101
```

`RGBA()` gives four numbers: red, green, blue, and one for how solid the colour is, which we do not need. The raw numbers run from 0 to 65535 and not from 0 to 255 [@goimage2026]. Divide by 257, and you have the scale that you know from SVG, because $65535 / 257 = 255$. The paper has three large and nearly equal numbers, which is almost white. As in SVG, `y` grows downwards.

Which pixel belongs to the leaf? Our rule says: one whose green value stands well above the two others.

```go file=examples/F6/c10leaf/main.go region=count-green
// countGreen counts the pixels whose green value stands well
// above their red and their blue value.
func countGreen(picture image.Image) int {
    n := 0
    size := picture.Bounds()
    for y := size.Min.Y; y < size.Max.Y; y++ {
        for x := size.Min.X; x < size.Max.X; x++ {
            r, g, b, _ := picture.At(x, y).RGBA()
            if g > r+6000 && g > b+6000 {
                n++
            }
        }
    }
    return n
}
```

The outer loop goes through the rows from top to bottom, and the inner loop goes through the pixels of one row from left to right, as you read a page. A ruler beside the leaf has told us that one pixel shows a square of 3 mm by 3 mm, which is \qty{9}{mm^2}.

```text file=examples/F6/c10leaf/session.txt region=run
$ go run . monday.png thursday.png
monday.png   150 green pixels, 1350 mm²
thursday.png 117 green pixels, 1053 mm²
```

So the caterpillar ate $1350 - 1053 = 297$ square millimetres, and that is 22 percent of Monday's leaf. The missing part is 33 pixels, and you can count them in the figure with a pencil.

The number 6000 in the rule was chosen by a person who looked at the leaf. A shadow, a yellow leaf or a green table needs another rule. So look at which pixels were counted, before you trust the count.

::: pitfall pit:f6-10-jpeg-changes-numbers
Phones save photographs as JPEG files. JPEG makes the file small by leaving out differences that the eye hardly notices, but your program notices them. Monday's leaf, saved as JPEG in good, middle and low quality, has 155, 165 and 112 green pixels in place of 150. For measurements, take the best quality that your camera offers, and keep the first file untouched, as you keep a raw table.
:::

## A dye and a camera

Pour blue food dye into water, and the water looks blue, because the dye swallows red light. The more dye, the less red comes back. So the red value of a photograph tells how much dye there is.

A first portion of dye lets a certain share of the red light through, say three quarters. A second portion lets three quarters of *that* through, and so does a third. After two portions $0.75 \times 0.75 = 0.5625$ of the light is left, and not one half. So the red value gives no straight line in the amount of dye, but its logarithm does.

Chemists call it the absorbance: divide the red value of clear water by the red value of the cup, and take the logarithm to base 10. The cup with clear water is the [[blank]]. Its absorbance is $\log_{10} 1 = 0$. For cup 5 below it is $\log_{10}(215.5 / 70.4) = 0.486$.

@fig:f6-10-dye-line shows the plan of the lab. Five cups of known strength give a calibration line, and the line tells the strength of the sixth.

::: figure fig:f6-10-dye-line {fig=f6-10-dye-line width=1 alt="Above, a row of six cups on white paper with 0, 2, 4, 6 and 8 spoons of stock, from clear to strong blue; the sixth has a question mark and a middle blue. A small square is marked in each cup. Below, a graph with the spoons of stock in 10 spoons to the right and the absorbance from 0 to 0.5 upwards. Five points lie close to a straight line through zero. A dashed line goes from 0.299 to the line and down to 4.92 spoons."}
From six cups to one number. Simulated data. The handbook has not tried this lab yet.
:::

The program takes the mean red value of a square of 40 by 40 pixels in each cup, with two loops like those of `countGreen`:

```go file=examples/F6/c10dye/main.go region=measure
stock := []float64{0, 2, 4, 6, 8} // spoons of stock in 10
left := []int{50, 162, 274, 386, 498, 610}
blank := meanRed(picture, left[0], 50, 40)
var absorbance []float64
for i := range left {
    red := meanRed(picture, left[i], 50, 40)
    a := math.Log10(blank / red)
    absorbance = append(absorbance, a)
    fmt.Printf("cup %d: red %5.1f, absorbance %.3f\n", i+1, red, a)
}
slope, start, err := fitLine(stock, absorbance[:5])
```

The slice `left` holds the left edge of the square in each cup, in pixels. You will put your own six numbers there. `absorbance[:5]` gives only the five known cups to `fitLine` from Chapter 5.

```text file=examples/F6/c10dye/session.txt region=run
$ go run . cups1.png
cup 1: red 215.5, absorbance 0.000
cup 2: red 162.1, absorbance 0.124
cup 3: red 123.3, absorbance 0.243
cup 4: red  93.6, absorbance 0.362
cup 5: red  70.4, absorbance 0.486
cup 6: red 108.3, absorbance 0.299
line: 0.0605 for each spoon, start 0.0008
cup 6 holds 4.92 spoons
```

The picture behind these numbers is simulated, with a true strength of 5 spoons in cup 6, small errors of the spoon and the noise of a camera. Five pictures of five new mixtures gave 4.92, 5.04, 4.89, 5.12 and 5.08 spoons.

::: lab lab:f6-10-dye-photograph (The lab with a photograph of a dye) {kind=home kit=kitchen adult=true number=29 hazard=0 minutes=60 replicates=5 people=none control="cup 1 with plain water, the blank"}
*Question.* How much blue dye is in a cup that somebody else has mixed?

*Your prediction.* Look at the six cups, and before you measure, write down how many spoons of stock cup 6 holds.

::: safety
Use food dye only. It stains skin, clothes and wood, so wear old clothes and work on a tray. Use plastic cups and no glass. An adult is there when children take part. Do not drink the water, and wash the cups before you use them for drinks.
:::

*You need.* Blue food dye, water, seven clear cups of the same kind, a spoon, white paper, a phone or a camera, and the program `examples/F6/c10dye`. The photograph shows no people.

*Steps.*

1. Make the stock: about 10 drops of dye in 200 mL of water. Stir.
2. Put 0, 2, 4, 6 and 8 spoons of stock into cups 1 to 5. Add water to 10 spoons in all, and stir.
3. Turn away. A helper puts from 1 to 8 spoons of stock into cup 6, adds water to 10 spoons, writes the number down and hides it.
4. Put the six cups in one row on white paper near a window, out of direct sunlight, with no shadow and no reflection of a lamp on them.
5. Take *one* photograph of all six cups from straight above, without flash. The camera sets its brightness anew for each picture, so never compare cups of two pictures.
6. Open the photograph in a picture viewer that shows the place of the pointer in pixels. For each cup, find the left edge and the top of a square of 40 by 40 pixels inside the water.
7. Put your numbers into `left` and in place of the 50 for the top, and run the program.
8. Do steps 2 to 7 five times, with new mixtures. The helper keeps the same number of spoons.

| Picture | Red of cup 1 | Red of cup 5 | Slope for each spoon | Cup 6, spoons |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

*What the numbers say.* Does the hidden number lie within the spread of your five values? Which was nearer, your eye or the program?

*What could be wrong.* If cup 5 looks almost black, dilute the stock. If the five points bend, look for a shadow or a reflection. A camera stores a number that grows more slowly than the amount of light, so your absorbance is smaller than that of a laboratory instrument. That does no harm, because all cups are in the same picture.

*Leave.* Pour the dyed water down the sink, wash the cups and the spoon, and wipe the table.

*Next.* Try a red dye. Which value must the program read now?
:::

Eric Kehoe and Lee Penn let their students measure blue food dye with phones in this way [@kehoe2013].

::: check chk:f6-10-half-the-red
Cup 2 has a red value of 162.1 and cup 1 has 215.5. One more cup holds twice as much dye as cup 2. Do you expect 108.7 or 121.9? Say which way of thinking gives which number.
:::
