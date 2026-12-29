---
title: Colours for every reader
---

In 1794 the chemist John Dalton wrote down that he confused scarlet with green, and pink with blue. He blamed a blue liquid inside his eyes, and asked that they be looked at after his death. The liquid was clear. Two centuries later, DNA from his kept eye tissue gave the answer: he lacked one of the three pigments with which most people tell colours apart [@hunt1995].

In groups of European descent about 8 in 100 men and 4 in 1,000 women confuse some reds and greens [@birch2012]. If your legend says "red is ill and green is healthy", this reader cannot use your picture, and may not tell you.

Do the three colours of our penguins pass? There are three tests.

**First test: is the colour the only sign?** No. A circle, a square and a triangle stay apart in each eye and on each printer. Never let the colour carry a message without a second sign: a shape, a word, a kind of line.

**Second test: does it work in grey?** Marks of different hue that are equally light become the same grey.

**Third test: does the mark stand out from the paper?** Yellow on white is hard to see for everybody. The luminance of a colour says how light it is, from 0 for black to 1 for white. The contrast with white paper is $1.05$ divided by the luminance plus $0.05$. It runs from 1 for white on white to 21 for black on white. The web guidelines ask for at least 3 for each part of a graph that a reader needs, and for 4.5 for small text [@wcag2023]. The program `examples/F6/c10contrast` works out both:

```text file=examples/F6/c10contrast/session.txt region=run
$ go run .
blue   luminance 0.107, contrast  6.7
brown  luminance 0.159, contrast  5.0
teal   luminance 0.230, contrast  3.7
yellow luminance 0.756, contrast  1.3
```

Blue, brown and teal pass. The yellow does not.

## Colours for amounts

So far a colour said *which one*. It can also say *how much*. Somebody counted the visits of bees to a flowering bush, ten hours a day for five days (an example with made-up numbers). Each of the fifty counts becomes a square: pale for few visits, dark for many.

::: definition def:f6-10-colour-scale (Colour scale) {lean="none: a term of drawing, not a statement of mathematics"}
A **colour scale** gives each value of a range one colour, so that neighbouring values have similar colours. For amounts, a good scale goes from light to dark in even steps.
:::

You have the tool already. A value can have a place between two colours as well as between two ends of an axis:

```go file=examples/F6/c10bees/main.go region=shade
// shade gives a colour between light blue for 0 visits and dark
// blue for most visits.
func shade(visits, most float64) string {
    red := place(visits, 0, most, 239, 30)
    green := place(visits, 0, most, 246, 58)
    blue := place(visits, 0, most, 255, 138)
    return fmt.Sprintf("rgb(%.0f %.0f %.0f)", red, green, blue)
}
```

A colour has three parts, red, green and blue, each from 0 to 255. So `shade` asks `place` three times. For 0 visits it gives `rgb(239 246 255)`, a pale blue, and for 20 visits `rgb(30 58 138)`, a dark one. For 10 visits it goes halfway in each part: `rgb(134 152 196)`.

Many programs offer a rainbow in place of this, from blue through green and yellow to red. It has no order that the eye knows: is yellow more than green? It has a sudden bright band where the data have none. And a red and a green of equal lightness become the same for a reader such as Dalton [@crameri2020]. @fig:f6-10-colours puts both scales and our three marks to the test.

::: figure fig:f6-10-colours {fig=f6-10-colours width=1 alt="Small pictures in three rows and three columns: as drawn, as Dalton saw, and in grey. First row: a circle, a square and a triangle; the colours come closer, but the shapes stay. Second row: a grid of days and hours in a rainbow scale; in grey, the highest and other values look alike. Third row: the same grid from pale to dark blue; in all columns the middle hours are darkest."}
The same pictures for three readers. The middle column is worked out with a model of an eye that lacks one pigment, as Dalton's did [@machado2009]. In the bottom row the message survives in each column: many bees at noon, and hardly any on the third day.
:::

::: check chk:f6-10-map-of-frogs
A map shows the number of frog species in each district, from red for few to green for many. Name two readers, or two moments, for which it fails, and repair it in one sentence.
:::
