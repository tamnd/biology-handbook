---
title: Solutions
---

## Are you ready?

::: answer chk:f6-02-ready
1. From top to bottom, one line after the other.
2. The number of the line, 7, and the number of the character in that line, 2, where the compiler stopped.
3. No. The compiler checks that the program follows the rules of the language. Whether the answer is right, you have to check against the world.
4. No. A difference of \qty{10}{g} is smaller than one step of the scale, so both birds can show the same number.
5. Add the three and divide the sum by 3.
:::

## Check yourself

::: answer chk:f6-02-boxes-by-hand
After the first line `eggs` holds 2. After the second, `eggs` holds 2 and `taken` holds 1. After the third, `eggs` holds 1 and `taken` still holds 1. After the fourth, `eggs` holds 1 and `taken` holds 0. The program prints `1 0`. The last change of `taken` does not bring the egg back, because the subtraction happened before it.
:::

::: answer chk:f6-02-becomes
The sign `=` is no claim that two sides are equal: it is an order to work out the right side and to put the result into the box on the left.
:::

::: answer chk:f6-02-which-type
The number of legs is counted: `int`. The length is measured: `float64`. Date and place are text: `string`. Alive or not has two answers: `bool`.
:::

::: answer chk:f6-02-mean-eggs
`eggs / nests` gives 1, because 3 fits into 5 once and the rest of 2 is dropped. On paper the mean is 5 divided by 3, about 1.67 eggs in a nest. The line is `meanEggs := float64(eggs) / float64(nests)`.
:::

::: answer chk:f6-02-glue
The first prints `3800150`, because `+` glues two texts. The second prints `3950`, because `+` adds two numbers. The quotation marks make the difference.
:::

::: answer chk:f6-02-find-the-tube
The letters are small in the list, and for a machine n and N are two characters. There may also be a space before or after the code. Print the entry with `%q`: it shows the letters as they are, and it shows a space beside the quotation mark. Its `len` is 4 if there is nothing extra.
:::

::: answer chk:f6-02-name-the-units
One good choice: `distanceMillimetres`, `timeSeconds` and `speedMillimetresPerSecond`. Then the answer is 5, and the snail moves 5 millimetres in each second. With metres and hours it would move \qty{5}{m} in each hour, which a snail can do too. Only the names tell you which one was meant.
:::

::: answer chk:f6-02-cancel
Beats for each minute times seconds gives nothing with a name. The time must be in minutes first: `timeMinutes := timeSeconds / secondsPerMinute`, with `const secondsPerMinute = 60.0`. Then `heartBeats := beatsPerMinute * timeMinutes`, and the minutes cancel.
:::

::: answer chk:f6-02-exact-numbers
0.5, 0.25 and 17 are exact, and so is 0.75, which is a half and a quarter. 0.3 is not: no sum of halves, quarters, eighths and so on ever reaches it.
:::

::: answer chk:f6-02-tolerance
\qty{50}{g} is a fair choice. Each of the two readings can be off by \qty{25}{g}, one up and one down, so two weighings of the same bird can differ by \qty{50}{g} with no change in the bird. A smaller tolerance would report a change that the scale made.
:::

::: answer chk:f6-02-hours
There are 3 doublings in one hour, so 63 in \qty{21}{h}. Ten doublings make 1,024 cells out of one, so 1,000 cells are nearly ten doublings ahead. The count overflows at doubling 54 and not at doubling 63, nine doublings or \qty{3}{h} earlier.
:::

## Recall

::: answer chk:f6-02-recall
1. It checks the source code against the rules of the language and translates it for the machine. It cannot find a wrong idea: a program that follows the rules and calculates the wrong thing passes.
2. They say which package the file belongs to, which kit it uses, and where the program starts and ends. The machine needs them, and they are the same in each of our small programs.
3. How far a single weighing lies from the mean, as a typical distance. It describes the spread of the weighings of this one bird.
4. The mean of the 100 leaves. The standard error falls with the square root of the number of leaves, so 100 leaves give one that is about $\sqrt{10}$, or 3.2, times smaller.
5. Because a correction can be wrong. With the raw data you can go back and see what was written on the day.
:::

## Problems

::: answer exr:f6-02-linked-boxes
`3 5`.
:::

::: solution exr:f6-02-linked-boxes
After the first line `eggs` holds 5. The second line makes the box `chicks` and copies the 5 into it. The third line puts 3 into `eggs` and touches nothing else. A copy is made once, at the moment of the line, and after that the two boxes have nothing to do with each other.
:::

::: answer exr:f6-02-two-kinds-of-division
1. 3 and 1. 2. 0 and 2. 3. 4 and 2. 4. Four racks are full, and 2 tubes are left for a fifth one.
:::

::: solution exr:f6-02-two-kinds-of-division
In part 2, 7 does not fit into 2 at all, so the rest is the whole 2. Check each pair by going back: 3 times 2 plus 1 is 7, and 4 times 12 plus 2 is 50.
:::

::: answer exr:f6-02-choose-type
1. `petals`, `int`. 2. `massGrams`, `float64`. 3. `scientificName`, `string`. 4. `sprouted`, `bool`. 5. `nestDegreesCelsius`, `float64`. 6. `meanEggs`, `float64`.
:::

::: solution exr:f6-02-choose-type
What is counted goes into an `int`, and what is measured goes into a `float64`. The mean of counts is not a count: 31 eggs in 12 nests give about 2.6 eggs in a nest, and an `int` would cut that to 2.
:::

::: answer exr:f6-02-read-the-message
1. In line 7. 2. The number 3950 with quotation marks. It should stand there with none. 3. The box would hold a text, and `+` would glue it.
:::

::: solution exr:f6-02-read-the-message
The fault is at the 14th character of the line, where the first quotation mark stands. The message says that a text, `"3950"`, cannot go into the box `massGrams`, because a box keeps its type for its whole life, and this one is an `int`. Otherwise `massGrams + 150` could later turn into `3950150`. So it is good that the machine stops here, at the line with the fault.
:::

::: answer exr:f6-02-unit-names
1. For example `massGrams`, `flightSeconds`, `hourOfDay`, `wingBeatsPerSecond` and `distanceMetres`. 2. `t2` and `Time`, because both are times.
:::

::: solution exr:f6-02-unit-names
Other names are as good if a stranger can read off what the value is and in which unit. With `t2` the bee flies \qty{600}{m} in \qty{120}{s}, so \qty{5}{m/s}. With `Time` the program divides 600 by 14 and gives about 43, and the compiler is content.
:::

::: answer exr:f6-02-mean-flipper
1. \qty{187.33}{mm}. 2. 187, because the rest is dropped. 3. The error is \qty{0.33}{mm}, too small for this ruler.
:::

::: solution exr:f6-02-mean-flipper
The sum is 562, and 3 fits 187 times into it, with a rest of 1. With `sumMillimetres := 181 + 186 + 195` the line is `fmt.Printf("%.2f mm\n", float64(sumMillimetres)/3)`, and it prints `187.33 mm`. The number 3 needs no conversion: a number that stands in the text of the program takes the type that it meets. The error does no harm here. It would do harm to the difference between two groups that are \qty{0.5}{mm} apart.
:::

::: answer exr:f6-02-percent
1. The first gives 0 and the second 85. 2. The second. For 1 of 3 beans it gives 33 and loses the 0.33 behind it.
:::

::: solution exr:f6-02-percent
The first friend divides 17 by 20 and gets 0, and 0 times 100 is 0. The second multiplies first, and 1700 divided by 20 is 85. The run gives `0` and `85`. The clean way is a conversion, `100 * float64(sprouted) / float64(sown)`.
:::

::: answer exr:f6-02-plate
1. Row 5, column 2. Sample 12 is in row 1, column 12, and sample 13 in row 2, column 1. 2. For sample 12. 3. Take 1 away before you divide, and add 1 at the end.
:::

::: solution exr:f6-02-plate
Four full rows hold 48 samples, so 49 and 50 start row 5. The line of part 2 gives 2, 2 and 5 for 12, 13 and 50, and the 2 for sample 12 is wrong. People count from 1, and the rest of a division starts at 0.

```go file=examples/F6/c02solplate/main.go region=program
func main() {
    const columns = 12
    sample := 50
    row := (sample-1)/columns + 1
    column := (sample-1)%columns + 1
    fmt.Println("row", row, "column", column)
}
```

```text file=examples/F6/c02solplate/session.txt region=run
$ go run .
row 5 column 2
```

Whoever tests a program should try the last place of a row and the first place of the next.
:::

::: answer exr:f6-02-fast-bee
1. No. The bee would fly nearly as fast as sound. 2. Metres for each minute. 3. It prints `5.0 m/s`.
:::

::: solution exr:f6-02-fast-bee
The number 300 is right and the unit behind it is wrong. A bee that covers \qty{300}{m} in a minute covers 300 divided by 60, or \qty{5}{m}, in a second.

```go file=examples/F6/c02solbee/main.go region=program
func main() {
    const secondsPerMinute = 60.0
    distanceMetres := 600.0
    timeMinutes := 2.0
    timeSeconds := timeMinutes * secondsPerMinute
    speedMetresPerSecond := distanceMetres / timeSeconds
    fmt.Printf("%.1f m/s\n", speedMetresPerSecond)
}
```

```text file=examples/F6/c02solbee/session.txt region=run
$ go run .
5.0 m/s
```

The unit in the output is text that a person typed. Check it against the names in the calculation.
:::

::: answer exr:f6-02-read-the-table
1. `individualCode`, `string`; `flipperMillimetres`, `float64`; `massGrams`, `float64`; `sex`, `string`. 2. NA is text, and an `int` holds only whole numbers. With 0 the mean would be \qty{2700}{g}. 3. \qty{3600}{g}.
:::

::: solution exr:f6-02-read-the-table
The flippers were read to the nearest mm, so an `int` holds them as well. The three masses add up to 10800, and 10800 divided by 3 is 3600. If a 0 stands for the fourth bird, the machine divides by 4 and gets 2700, which is less than each bird that was weighed. A missing value is not a small value. Chapter 7, Files and tables, shows how a program keeps the two apart.
:::

::: answer exr:f6-02-exact-claim
The error is about $4 \times 10^{-17}$, far below that of a pipette. The person has a point about `==`.
:::

::: solution exr:f6-02-exact-claim
A machine builds its numbers from halves, and one tenth is not such a sum. A pipette for \qty{0.1}{mL} that is good to \qty{0.001}{mL} is wrong by more than ten million million times as much. Sums by hand have larger errors, because people round and slip. The person is right about one thing: a program that asks whether the sum *equals* 0.3 gets the answer no. The remedy is a tolerance and not a pencil.
:::

::: hint exr:f6-02-point-that-does-not-help
Look at `sprouted`. Its type is fixed, and a number without a box takes the type of the value that it meets. Which whole number is the same as `20.0`?
:::

::: answer exr:f6-02-point-that-does-not-help
1. It becomes an `int`, the whole number 20, so 17 divided by 20 drops the rest and gives 0. 2. `share := float64(sprouted) / 20.0`, or keep the line and make the box with `sprouted := 17.0`. The line `float64(sprouted) / float64(sown)` is better than both, because the 20 has a name. 3. The compiler refuses, because `0.5` is no whole number and cannot become an `int` without being cut. That is better: a message costs a minute, and a silent 0 can cost a study.
:::

::: hint exr:f6-02-colony
Multiply both sides by 4, divide by $\pi$, then take the square root. For the name, write the word "Square" in front of the unit.
:::

::: answer exr:f6-02-colony
$d = \sqrt{4A/\pi}$, and with \qty{12.6}{mm^2} this is $\sqrt{16.04}$, about \qty{4.0}{mm}. In a program, `areaSquareMillimetres := 12.6` holds the area, and `diameterMillimetres := math.Sqrt(4 * areaSquareMillimetres / math.Pi)` is the line that counts. With `%.1f mm` it prints `4.0 mm`.

Back into the formula: $\pi \times 4.0^2 / 4$ is \qty{12.57}{mm^2}, which rounds to 12.6. A slip in solving for $d$ would show up here.
:::

::: hint exr:f6-02-order-of-adding
The machine works from left to right and keeps 15 or 16 digits. What does it hold after the first step?
:::

::: answer exr:f6-02-order-of-adding
The first prints `0` and the second `1e-12`. In the first, whale and bacterium are added, the bacterium falls off the end of the digits, and the whale is taken away from itself. In the second the whale is gone before the bacterium comes. On paper you may change the order of a sum as you like, and with floating-point numbers you may not. So add from small to large: the ten million plankton animals first, then the 40 fish, then the whale. The small ones grow into a sum that is large enough to survive beside the whale.
:::

::: hint exr:f6-02-mean-of-pictures
200 plus 100 has to pass the edge of the ring before anything is divided. Either give it a larger ring, or make the numbers smaller first.
:::

::: answer exr:f6-02-mean-of-pictures
1. The sum in a `byte` is 44, and half of it is 22. 2. `(int(first) + int(second)) / 2` adds in a larger box, and `first/2 + second/2` halves before it adds. Both give 150. 3. For 201 and 101 the first gives 151, and the second gives 100 + 50 = 150, because each half drops a rest of 1. The first is right, so use that one. The second is off by at most one shade.
:::
