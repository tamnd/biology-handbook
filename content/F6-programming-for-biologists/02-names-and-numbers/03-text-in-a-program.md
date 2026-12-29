---
title: Text in a program
---

A tube of blood goes into the freezer on Torgersen Island. On the lid, in pencil, stands N1A2. The code has a grammar: nest 1, adult 2. Half a year later somebody in a warm laboratory types the code into a list. All that holds the blood and the bird together is four characters.

A text in a program stands between quotation marks and has the type `string`. The marks show where the text begins and ends, and they are not part of it.

What can you do with text? You can put two pieces together with `+`. You can ask for its length with `len`. You can ask whether two texts are the same with `==`, two equals signs, and the answer is a `bool`. Think each of these through before you read the output:

```go file=examples/F6/c02label/main.go region=program
func main() {
    nest := "N1"
    adult := "A2"
    code := nest + adult
    fmt.Println(code, len(code))
    name := "Adélie"
    fmt.Println(name, len(name))
    typed := "N1A2 "
    fmt.Println(code, typed, code == typed)
    fmt.Printf("%q %q\n", code, typed)
}
```

```text file=examples/F6/c02label/session.txt region=run
$ go run .
N1A2 4
Adélie 7
N1A2 N1A2  false
"N1A2" "N1A2 "
```

Line 1 is as you expect. `"N1" + "A2"` gives `N1A2`, with 4 characters. The sign `+` glues text and adds nothing in between. If you want a space, you glue a space.

Line 2 is odd. Count the letters of Adélie: six. The machine says 7.

Line 3 is worse. Two codes that look the same are not the same. The machine says `false`.

## Seven for six letters

A machine keeps text as small numbers, and `len` counts these small numbers and not the letters. Each one fills a byte, a piece of memory that can hold a number from 0 to 255. The plain letters of English take one byte each. Letters with accents take two, and most of the Vietnamese letters with two marks take three. @fig:f6-02-letters lays the name out.

::: figure fig:f6-02-letters {fig=f6-02-letters width=0.92 alt="The six letters of Adélie, each above a box with its number. Under the é stand two boxes, 195 and 169."}
Six letters, seven bytes. The é takes two, so `len` gives 7. For the letters A, C, G and T one letter is one byte.
:::

For DNA this costs you nothing: `len("ATGACC")` is 6. For names of people, places and species, `len` is not a count of letters.

## The space that you cannot see

The third line of the output holds the more common fault. Somebody typed a space after the code. For the machine it is a character like all others, so `"N1A2"` and `"N1A2 "` are two different texts. A program that searches the freezer list for N1A2 does not find this tube, and it says so with full confidence.

The last line of the program is the repair for your eyes. `%q` prints a text with its quotation marks, and there is the space, between the 2 and the mark. When a program tells you that two equal things are different, print both with `%q` first.

## Printing with places

`fmt.Printf` is a new tool from the kit `fmt`. Its first text is a form with empty places, like a label with blanks to fill in, and each place starts with a percent sign [@gofmtpkg2026]. The values follow in the same order. Here is the whole bird:

```go file=examples/F6/c02record/main.go region=program
func main() {
    code := "N1A2"
    flipperMillimetres := 186
    beakMillimetres := 39.5
    clutchComplete := true
    fmt.Printf("%T %T\n", code, flipperMillimetres)
    fmt.Printf("%T %T\n", beakMillimetres, clutchComplete)
    fmt.Printf("%s: flipper %d mm, beak %.1f mm\n",
        code, flipperMillimetres, beakMillimetres)
    fmt.Printf("clutch complete: %v\n", clutchComplete)
}
```

```text file=examples/F6/c02record/session.txt region=run
$ go run .
string int
float64 bool
N1A2: flipper 186 mm, beak 39.5 mm
clutch complete: true
```

| Place | Takes | Prints |
| --- | --- | --- |
| `%d` | an `int` | the whole number |
| `%f` | a `float64` | six digits after the point |
| `%.1f` | a `float64` | one digit after the point, rounded |
| `%s` | a `string` | the text |
| `%q` | a `string` | the text in quotation marks |
| `%v` | any value | the value in its usual form |
| `%T` | any value | the type of the value |

The two characters `\n` end the line. `Println` does this for you, and `Printf` does not. A call may run over two lines if the first one ends with a comma.

In the first two lines of the output, `%T` tells you which type the machine gave to each box. Now look at the third line. One digit after the point is what the calipers of the study could give [@gorman2014]. `%.6f` would print `39.500000`, and nobody has measured a beak to a millionth of a millimetre. You choose the digits, and you should print no more than you measured.

**Change one line.** Change `%.1f` to `%.0f`. The beak has \qty{39.5}{mm}. Which whole number do you expect? Run it, and then try the same with a beak of \qty{38.5}{mm}. A half goes to the even neighbour here, and few people guess that.

::: check chk:f6-02-glue
What does `fmt.Println("3800" + "150")` print, and what does `fmt.Println(3800 + 150)` print?
:::

::: check chk:f6-02-find-the-tube
A list of 90 tubes holds the code `n1a2`, and a program that looks for `"N1A2"` reports that there is no such tube. Name two different things that could be wrong with the code in the list. How would you look for each?
:::
