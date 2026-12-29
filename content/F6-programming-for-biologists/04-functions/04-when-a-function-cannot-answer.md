---
title: When a function cannot answer
---

Phage lambda is a virus of bacteria. Its [[dna>|DNA]] can be written as a text of 48,502 letters, and the text begins with `GGGCGGCGACCT`. Each letter stands for one of four building blocks: A, C, G or T. In the double strand, G stands across from C, and this pair holds together more firmly than A with T. So the share of G and C is one of the first things that a biologist asks about a piece of DNA.

Count by hand. The twelve letters are G G G C G G C G A C C T. There are six G and four C, one A and one T. The share is $10/12 = 0.83$. With the loop of Chapter 3, Choices and loops, the function is soon written:

```go file=examples/F6/c04firstshare/main.go region=program
// gcFraction gives the share of G and C among the letters of s.
func gcFraction(s string) float64 {
    count := 0
    for i := range len(s) {
        if s[i] == 'G' || s[i] == 'C' {
            count++
        }
    }
    return float64(count) / float64(len(s))
}
```

We call it with the twelve letters, with the same letters typed small, and with an empty text `""`:

```text file=examples/F6/c04firstshare/session.txt region=run
$ go run .
0.83
0.00
NaN
```

The first answer is right. Now the other two.

- `0.00` for the small letters is false. For the machine, `g` and `G` are two different signs, so the function counted nothing. The output looks like a result, but it is a lie in a clean shirt.
- `NaN` means "not a number". The function divided 0 by 0. NaN is at least honest, but it says neither where it comes from nor why, and each sum with a NaN gives NaN again.

What should the function say about an empty text? Not 0, because 0 is a true answer for `ATTA`, and no other number. The function needs a second way out.

## A second value for the trouble

In Go this way out is a second result. Its type has the name `error`. An **error value** is a value that says that a function has no answer, and why. When all went well it is `nil`, the word of Go for "nothing here".

```go file=examples/F6/c04share/main.go region=function
// gcFraction gives the share of G and C among the letters of s,
// a number from 0 to 1. It gives an error when s is empty or
// holds a letter other than A, C, G and T.
func gcFraction(s string) (float64, error) {
    if len(s) == 0 {
        return 0, fmt.Errorf("the sequence is empty")
    }
    count := 0
    for i := range len(s) {
        switch s[i] {
        case 'G', 'C':
            count++
        case 'A', 'T':
            // a good letter, but not one that we count
        default:
            return 0, fmt.Errorf("letter %q at place %d "+
                "is not A, C, G or T", s[i], i+1)
        }
    }
    return float64(count) / float64(len(s)), nil
}
```

Read it from the top:

- When `len(s)` is 0, `return` leaves the function at once. `fmt.Errorf` makes an error value from a text. Beside it stands a 0 that nobody should use.
- In the loop, G and C are counted, and A and T pass. Every other sign ends at `default`, and the function leaves with an error. The text names the letter and its place. `fmt.Errorf` fills the gaps as `fmt.Printf` does. We add 1 to `i`, because a biologist counts letters from 1.
- When the last line is reached, all letters were good. The share goes back with `nil`.

The caller now gets two values and has to look at the error first:

```go file=examples/F6/c04share/main.go region=report
// report prints the share of G and C, or why there is none.
func report(s string) {
    share, err := gcFraction(s)
    if err != nil {
        fmt.Println("no answer:", err)
        return
    }
    fmt.Printf("%.2f\n", share)
}
```

`err != nil` asks "is there an error?". If there is one, the function prints it and leaves. Only below this question may you use `share`. You will meet these lines in each Go program that does real work.

Here is `report` with the twelve letters, with the same letters and an N in place 7, and with the empty text:

```text file=examples/F6/c04share/session.txt region=run
$ go run .
0.83
no answer: letter 'N' at place 7 is not A, C, G or T
no answer: the sequence is empty
```

Where there is a share, you see a number. Where there is none, you see a sentence that you can act on. @fig:f6-04-gc-answers puts the two versions side by side.

::: figure fig:f6-04-gc-answers {fig=f6-04-gc-answers width=1 alt="A table with three strips of letters: GGGCGGCGACCT, the same with a ringed N in place 7, and an empty strip. In the column number only the answers are 0.83, 0.75 and NaN. In the column number or error they are 0.83, letter N at place 7, and the sequence is empty."}
Three texts and two functions. A function that can give only a number answers 0.75 for the second text and hides the N. A function with an error value says what is in the way.
:::

## The forgotten second value

What if you forget the error, and write `share := gcFraction("GGGCGGCGACCT")`? You get a letter: `assignment mismatch: 1 variable but gcFraction returns 2 values`.

So an answer that may fail cannot slip into your program unseen. You have to give the second value a name, and Go also refuses a new name that you never use.

## Which letters are good is a choice

The machines that read DNA write N where they could not tell the letter. Our function refuses an N. Another function could skip it and count the rest. The choice depends on the question. What you owe to the user of the function is a comment that says which one you made.

::: check chk:f6-04-first-version-n
What does the first version, with one result, give for `GGGCGGNGACCT`? Count by hand. Why is this answer harder to notice than NaN?
:::

::: check chk:f6-04-zero-or-error
For each question say whether 0 is a good answer or whether an error is needed. (a) The share of G and C in `ATTA`. (b) The mean mass of the fish in an empty net. (c) The number of fish in an empty net. (d) The minutes for one doubling in a flask that did not grow.
:::
