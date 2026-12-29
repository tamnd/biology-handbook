---
title: A mass in a named box
---

A penguin does not sit still on a scale. So she was weighed in a bag [@gorman2014], and the scale shows the bird and the bag together. Say that it shows \qty{3950}{g} and that the empty bag weighs \qty{150}{g}. (These two numbers are made up.)

On paper you write three lines:

1. The scale says 3950.
2. The bag weighs 150.
3. Take 150 from 3950, cross out the 3950, and write 3800.

The third line needs the 3950 and the 150 to be there still. In Chapter 1 the machine said its sentence and forgot it. Now it has to keep a number from one line to the next. For this it needs a place in its memory, and you need a word for that place.

A **variable of a program** is a place in the memory that has a name and holds a value. Think of a box with a label on it. You look into the box by its label, and you can put a new value in. This is not the variable of a biologist, who means a thing that differs from one animal to the next.

```go file=examples/F6/c02mass/main.go region=program
package main

import "fmt"

func main() {
    massGrams := 3950
    bagGrams := 150
    massGrams = massGrams - bagGrams
    fmt.Println(massGrams, "g")
}
```

Four lines stand in the middle. The first makes a box, names it and puts 3950 in. The second makes another box. The third looks into both, subtracts, and puts the result into the first box. The fourth writes what is in the box, and then the letter. @fig:f6-02-boxes shows the memory after each of them.

::: figure fig:f6-02-boxes {fig=f6-02-boxes width=1 alt="Four rows, one for each line. The box massGrams holds 3950, 3950, 3800 and 3800. The box bagGrams holds 150 from the second row on. At the end the screen shows 3800 g."}
The tint marks what is new. The third line changes one box and leaves the other as it was, and the value 3950 is gone.
:::

Now run it.

```text file=examples/F6/c02mass/session.txt region=run
$ go run .
3800 g
```

The output is \qty{3800}{g}. A house cat weighs about as much, so the number can be true. The machine writes `3800` with no comma and no space between the thousands, and you must type it to the machine in the same way.

## Two signs that look alike

The sign `:=` makes a new box and fills it. The sign `=` puts a new value into a box that is there already. Neither of them says that two things are equal. Read `=` as "becomes": the mass becomes the mass minus the bag. As an equation, `massGrams = massGrams - bagGrams` would be nonsense. As an instruction it is what you did with your pencil: look, subtract, cross out, write.

The machine works out the right side first. Only then does it touch the box on the left. So the old value is still there while the machine reads it, and it is gone when the line ends.

A name starts with a letter and has no spaces. Several words are pushed together, and each new word starts with a capital letter: `massGrams`. Capitals count, so `massGrams` and `massgrams` are two different names.

## What the compiler says

Almost everyone writes `:=` twice in the first week. Here is the message when the third line reads `massGrams := massGrams - bagGrams`:

```text file=examples/F6/c02mass/session.txt region=again
$ go run .
# mass
./main.go:8:12: no new variables on left side of :=
```

Line 8 asks for a new box with a name that is already taken, and the compiler finds nothing new to make. Delete the colon, and the program runs.

The second message surprises people more. You measure the flipper too, and you add the line `flipperMillimetres := 186`, but you do not use the number yet.

```text file=examples/F6/c02mass/session.txt region=unused
$ go run .
# mass
./main.go:8:2: declared and not used: flipperMillimetres
```

The compiler refuses a box that nobody looks into. A value that you store and never use is often a mistake: you meant to use it, or you typed another name further down. Take the line out until you need it, or print the value.

**Change one line.** In the first program, exchange the third and the fourth line, so that the machine prints before it subtracts. Write down what the screen will show. Then run it.

::: check chk:f6-02-boxes-by-hand
A nest holds two eggs, and a skua takes one. The program has the lines `eggs := 2`, then `taken := 1`, then `eggs = eggs - taken`, then `taken = 0`, and then `fmt.Println(eggs, taken)`. Draw the boxes after each line. What does the program print?
:::

::: check chk:f6-02-becomes
A friend reads `massGrams = massGrams - bagGrams` and says: "That is false. A number cannot be equal to itself minus 150." What do you answer in one sentence?
:::
