---
title: A walk along DNA
---

*Escherichia phage lambda* is a virus that lives on bacteria. Its genes are written in [[dna>|DNA]], a long molecule built from four kinds of parts, the bases A, C, G and T. The order of the bases carries the message, so a biologist can write the DNA down as a text in four letters. The text of phage lambda has 48,502 letters [@sanger1982]. A person who looked at each of them with a finger on the page would need two working days. This is work for a loop.

One question about such a text is how many of its letters are G or C. In the molecule, G and C hold the two strands together more firmly than A and T do, so this count says something about how the DNA behaves when it is warmed. Chapter 8, Sequences, comes back to it. Here we only want to count.

Take six letters, made up for this section: `ATGCGA`. By hand you put a finger on the first letter, ask "G or C?", and move on by one. After the last letter you have found three. A finger that moves by one is what we need, and in a program the finger is a number.

## The finger is a number

If the box `dna` holds a text, then `dna[0]` is its first letter, `dna[1]` the second, and so on. The number in the brackets is called the index. It says how many letters stand before this one, and that is why the first letter has the index 0. Biologists count otherwise: for them the first letter is letter 1. Both are right, and mixing them is a classic fault. In this book "letter 1" is the first letter, and "index 0" is the same place in Go.

```go file=examples/F6/c03walk/main.go region=loop
dna := "ATGCGA"
gc := 0
for i := 0; i < len(dna); i++ {
    if dna[i] == 'G' || dna[i] == 'C' {
        gc++
    }
    fmt.Printf("i = %d   letter %q   gc = %d\n", i, dna[i], gc)
}
fmt.Println(gc, "of", len(dna), "letters are G or C")
```

```text file=examples/F6/c03walk/session.txt region=run
$ go run .
i = 0   letter 'A'   gc = 0
i = 1   letter 'T'   gc = 0
i = 2   letter 'G'   gc = 1
i = 3   letter 'C'   gc = 2
i = 4   letter 'G'   gc = 3
i = 5   letter 'A'   gc = 3
3 of 6 letters are G or C
```

The line with `for` now has three parts with semicolons between them. Read them as three answers.

- `i := 0` says where to begin. It is done once, before the first round.
- `i < len(dna)` says when to go on. The machine asks this before each round, and with the answer `false` the loop ends. `len(dna)` is the number of letters, here 6.
- `i++` says how to move. It is done after each round.

The letter `'G'` stands in single marks because it is one letter and not a text. The sign `%q` prints a letter with its marks. @fig:f6-03-walk-along-dna follows the finger through all six rounds.

::: mechanism mech:f6-03-walk (One round for each letter)
1. The finger `i` stands at index 0, on an A. Nothing is counted.
2. `i++` moved the finger to index 1, on a T. `gc` stays 0.
3. At index 2 is a G, and `gc` becomes 1.
4. At index 3 is a C. The `||` accepts it too, and `gc` becomes 2.
5. At index 4 is a G, and `gc` becomes 3.
6. At index 5 is an A, and `gc` stays 3. Then `i++` makes `i` equal to 6. Now `i < len(dna)` is false, and the loop is over.

::: figure fig:f6-03-walk-along-dna {fig=f6-03-walk-along-dna width=1 alt="Six panels. Each shows the same strand of DNA as a row of six letters, A T G C G A, from the 5' end to the 3' end, with a pointer named i under one letter and a box gc beside it. From panel to panel the pointer moves from index 0 to index 5, and gc holds 0, 0, 1, 2, 3 and 3."}
The loop walks along the strand. Watch two things: the finger moves by one in each panel, and the box `gc` changes only when the letter is G or C. The marks 5' and 3' name the two ends of a strand, which is read from 5' to 3'.
:::
:::

Each line of the output above is one panel of the figure. When a loop puzzles you, let it print a line in each round, on a short text.

## A real piece

Here are the first 48 letters of phage lambda. The loop looks a little different: `range` over a text gives two values in each round, the index and the letter. We need only the letter, and the sign `_` stands for a value that we do not want to keep.

```go file=examples/F6/c03lambda/main.go region=count
dna := "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTT"
gc := 0
for _, letter := range dna {
    if letter == 'G' || letter == 'C' {
        gc++
    }
}
share := 100 * float64(gc) / float64(len(dna))
fmt.Printf("%d of %d letters, %.1f percent\n", gc, len(dna), share)
```

```text file=examples/F6/c03lambda/session.txt region=run
$ go run .
24 of 48 letters, 50.0 percent
```

The two words `float64` in the line of the percentage turn whole numbers into numbers with a decimal point before the division. You know from Chapter 2 what happens without them, and @exr:f6-03-zero-percent shows it once more.

Is 50.0 percent a possible value? A share must lie between 0 and 100, so yes. For the whole genome a count of the public record gives 49.9 percent, which is close. But do not trust a short piece too far. Count the first twelve letters yourself: 10 of 12 are G or C, or 83 percent. F4 told you how small samples behave.

::: check chk:f6-03-index-or-letter
In `ATGCGA`, which letter is `dna[3]`? Which letter does a biologist mean by "letter 3"?
:::

::: check chk:f6-03-only-g
You want to count only the letter G in the six letters. Which part of the program do you change, and what does the last line print then?
:::
