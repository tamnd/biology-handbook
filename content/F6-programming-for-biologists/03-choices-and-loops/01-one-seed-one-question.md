---
title: One seed, one question
---

Put one dried bean on your palm. It is spring, you have a small bed and more beans than places, and you want to sow the heavy ones. So you lay the bean on a balance, read \qty{420}{mg}, and compare this number with the limit that you chose, \qty{350}{mg}. It is heavier: sow it. A lighter bean goes to the kitchen.

You asked a question that has only two answers, yes or no. You took one way and left the other, and after that you went on with your day. @fig:f6-03-two-ways draws it.

::: figure fig:f6-03-two-ways {fig=f6-03-two-ways width=1 alt="A bean with the box massMilligrams above it, which holds 420. An arrow leads to the question more than 350? Two ways part from it. The upper way, marked true, leads to a pot with a bean in the soil and the words sow it. The lower way, marked false, leads to a kitchen bowl and the words keep it. Both ways meet again on the right, marked go on."}
Two ways, and the bean takes one of them. After that the ways meet, and the program goes on with the next line.
:::

Here is the same in Go:

```go file=examples/F6/c03seed/main.go region=program
// One bean, one question: is it heavy enough to sow?
package main

import "fmt"

func main() {
    massMilligrams := 420
    limitMilligrams := 350

    if massMilligrams > limitMilligrams {
        fmt.Println("sow it")
    } else {
        fmt.Println("keep it for the kitchen")
    }
}
```

```text file=examples/F6/c03seed/session.txt region=run
$ go run .
sow it
```

The first two lines in `main` fill two boxes. The line with `if` compares them: is the number in `massMilligrams` greater than the one in `limitMilligrams`? The answer is a value of the type `bool` from Chapter 2, either `true` or `false`. With `true` the machine carries out the lines in the first pair of braces and jumps over the second. With `false` it does the opposite. It never carries out both.

::: definition def:f6-03-conditional (Conditional statement)
A **conditional statement** carries out some lines of a program only if a condition is true. In Go it starts with `if`, then comes the condition, then the lines between braces. A part with `else` may follow. It holds the lines for the case that the condition is false.
:::

Now change one line. Make `massMilligrams` equal to 350 and predict the output before you run it. A bean of \qty{350}{mg} is not heavier than \qty{350}{mg}, so the answer is `false`, and the bean goes to the kitchen. If you meant "350 or more", write `>=`. A sentence such as "we sowed the seeds over 350 mg" leaves this doubt in a report too, so say what happens at the limit.

| In Go | Question | With 420 and 350 |
| --- | --- | --- |
| `a > b` | is a greater than b? | `true` |
| `a < b` | is a less than b? | `false` |
| `a >= b` | is a greater than b, or equal to it? | `true` |
| `a <= b` | is a less than b, or equal to it? | `false` |
| `a == b` | are they equal? | `false` |
| `a != b` | are they different? | `true` |

Look at the fifth line. The question "are they equal?" has two signs, `==`, because one `=` has a job already: it puts a value into a box.

You can join questions. `&&` means "and": both must be true. `||` means "or": one is enough, and both are fine too. `!` turns an answer around. For a bean of 300 to 400 mg you write `massMilligrams >= 300 && massMilligrams <= 400`.

::: pitfall pit:f6-03-else-line (The word else on a line of its own)
Many people put `else` on a new line, and it looks tidy:

```go file=examples/F6/c03seed/testdata/else.go.txt region=else
if massMilligrams > limitMilligrams {
    fmt.Println("sow it")
}
else {
    fmt.Println("keep it for the kitchen")
}
```

The compiler refuses it:

```text file=examples/F6/c03seed/session.txt region=else-run
$ go run main.go
# command-line-arguments
./main.go:13:2: syntax error: unexpected keyword else, expected }
```

The letter says that the word `else` was not expected at this place. In Go the end of a line ends the instruction, if the line could end there, and a closing brace is such an end. So the `if` was over, and `else` stood there with nothing before it. Write `} else {` on one line.
:::

## More than two ways

A seed merchant sorts beans into three boxes: large, middle and small. For a choice with several ways there is `switch`. It asks the questions from the top down, takes the first case whose answer is yes, and leaves out the rest. If no answer is yes, it takes `default`.

```go file=examples/F6/c03classes/main.go region=switch
switch {
case massMilligrams > 400:
    fmt.Println("large")
case massMilligrams > 300:
    fmt.Println("middle")
default:
    fmt.Println("small")
}
```

With a bean of 480 mg this prints `large`. The second question, "more than 300?", is true for this bean as well. It was never asked, because the first yes ended the matter. So the order counts. Now exchange the first two cases:

```go file=examples/F6/c03falseclasses/main.go region=cases
case massMilligrams > 300:
    fmt.Println("middle")
case massMilligrams > 400:
    fmt.Println("large")
```

The bean still has 480 mg, and now the program prints `middle`. No message came. The compiler checks the grammar, and the grammar is right. With this order no bean can ever be large, since each bean over 400 is over 300 too and is caught by the first case.

How could you have noticed? Try one bean for each box: 480, 350 and 250. If one of the boxes stays empty, look at the order of the questions.

::: check chk:f6-03-at-the-limit
In the right version with three boxes, into which box does a bean of exactly 400 mg go? And one of exactly 300 mg?
:::

::: check chk:f6-03-join-questions
A seed is worth sowing if it is heavier than 350 mg and has no hole. The box `holes` contains the number of holes. Write the condition after `if`.
:::
