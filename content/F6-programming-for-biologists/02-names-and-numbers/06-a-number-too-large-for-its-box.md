---
title: A number too large for its box
---

Two pictures of one yeast cell lie before you, taken through a microscope with little light. You want to add them, spot by spot, to get one brighter picture. In a grey picture each spot is often one byte: 0 is black, 255 is white, and there are 256 shades in all [@cromey2010]. Take one spot on the cell. It is 200 in the first picture and 100 in the second. What is it in the sum?

```go file=examples/F6/c02pixels/main.go region=program
func main() {
    var first byte = 200
    var second byte = 100
    fmt.Println(first + second)
    fmt.Println(int(first) + int(second))
}
```

```text file=examples/F6/c02pixels/session.txt region=run
$ go run .
44
300
```

The two spots were bright, and their sum is 44, almost black. In the picture the brightest part of the cell gets a dark hole. Somebody could write a paper about that hole.

This program has a new way to make a box. The word `var` names the box and says its type in words, `var first byte = 200`. You need it here, because `first := 200` would make an `int`. The type `byte` holds the whole numbers from 0 to 255 and nothing else.

## A counter that starts again

Think of a counter on a gate that has two wheels and shows 00 to 99. Visitor 99 has gone through, and one more comes. The counter shows 00. A byte works like that with 256 places, as @fig:f6-02-byte-ring shows. When a result is too large for the box, we say that it overflows.

::: figure fig:f6-02-byte-ring {fig=f6-02-byte-ring width=0.95 alt="A ring on which 255 stands beside 0. An arc goes 100 steps from 200 past 0 to 44. Beside it a bright square plus a middle one equals an almost black one."}
The numbers of a byte stand in a ring. From 200, a walk of 100 steps passes 255 and ends at 44, so two bright spots add up to a dark one.
:::

By hand: 200 plus 100 is 300, and 300 minus 256 is 44. The language promises exactly this for a byte [@gospec2026]. The second line of the program is the repair. Move both numbers into larger boxes first, with `int(...)`, and add there.

## Bacteria fill the largest box

An `int` is a much larger box. On the computers that people use now it holds whole numbers up to 9,223,372,036,854,775,807. No egg count will get there. But life can double.

A bacterium of the species *Escherichia coli* can divide every \qty{20}{min} when it is warm and well fed. That is the shortest time known for the strain that was studied [@donachie2023]. Start with one cell. After one doubling there are 2, after ten there are 1,024, and after 62 there are 4,611,686,018,427,387,904. We put this last number into a box and go on.

```go file=examples/F6/c02doubling/main.go region=program
func main() {
    cells := 4611686018427387904 // 1 cell, doubled 62 times
    fmt.Println(cells)
    cells = cells * 2
    fmt.Println(cells)
    cells = cells * 2
    fmt.Println(cells)
}
```

```text file=examples/F6/c02doubling/session.txt region=run
$ go run .
4611686018427387904
-9223372036854775808
0
```

Minus nine million million million bacteria. One doubling later there are none. No message came, because the language allows it: the count went round its ring, and half of the ring of an `int` lies below zero [@gospec2026]. @fig:f6-02-doubling shows the day on which this happens.

::: figure fig:f6-02-doubling {fig=f6-02-doubling width=1 alt="The number of cells against time in hours, on a logarithmic axis. A straight line rises from one cell and meets the largest int, a dashed line, at 21 hours."}
One cell that doubles every \qty{20}{min}, on paper and with no limit to its food. The vertical axis has equal steps for each factor of 100,000. After \qty{21}{h} the count no longer fits into an `int`.
:::

But can the count before the fall be true?

::: example ex:f6-02-elephant (What would the cells weigh?)
One cell of *E. coli* has a mass of about \qty{1}{pg}, which is $\qty{1e-12}{g}$ [@bionumbersecolimass]. The count of cells after 62 doublings is about $4.6 \times 10^{18}$. Together they weigh

$$ m = 4.6 \times 10^{18} \times \qty{1e-12}{g} = \qty{4600000}{g} = \qty{4600}{kg}. $$

That is the mass of an African elephant (*Loxodonta africana*) [@tacutu2018], grown in one flask in less than \qty{21}{h}.
:::

So the biology broke long before the box did. In a real flask the food runs out and the cells stop. Before you choose a box, ask what the largest true value could be.

For numbers that are truly huge there is `float64`. It goes up to about $1.8 \times 10^{308}$ [@gomath2026]. The price is that it keeps only the first 15 or 16 digits, as the next section shows.

**Change one line.** In the program for the two pictures change `100` to `55`, and then to `56`. Predict the first line of the output for both.

::: check chk:f6-02-hours
How many doublings are there in \qty{21}{h}, at one doubling every \qty{20}{min}? Why does a count that starts with 1,000 cells overflow earlier, and by about how many doublings?
:::
