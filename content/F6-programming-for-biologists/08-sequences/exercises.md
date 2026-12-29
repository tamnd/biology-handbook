---
title: Exercises
---

The data are in the folders `lambda-genome` and `lambda-genes` of the book. A "letter" is counted from 1, and an "index" from 0.

::: exercise exr:f6-08-fasta-by-hand {level=1 kind=context}
A file holds these four lines: `>end of a phage`, `GGGCG`, `GCGAC`, `CT`.

1. What are the two texts that `readFasta` gives back?
2. How many signs has the file, line ends counted?
3. Which three-letter pieces of the sequence would you miss if you searched each line by itself?
:::

::: exercise exr:f6-08-other-strand-by-hand {level=1 kind=computation}
Write the reverse complement of `ATGCCGTAA`. Which codons does the other strand have in its first frame? Is there a start or a stop among them?
:::

::: exercise exr:f6-08-step-of-one {level=1 kind=computation}
A student writes a program to print the codons of a short gene.

```go file=examples/F6/c08step/main.go region=program
dna := "ATGGCTTGGTAA"
for i := 0; i+3 <= len(dna); i++ {
    fmt.Print(dna[i:i+3], " ")
}
```

1. Predict the output.
2. Which one change gives the codons?
3. Is the output of the wrong program of any use?
:::

::: exercise exr:f6-08-three-frames-by-hand {level=1 kind=computation}
Translate `ATGGCTTGGTAA` in its three frames, with the wheel of @fig:f6-08-codon-wheel. Which frame could be the end of a gene?
:::

::: exercise exr:f6-08-read-the-windows {level=1 kind=data}
Use the output of `c08windows` in @sec:the-letters-of-lambda-counted.

1. Which window has the lowest share of G and C, and how many of its letters are A or T?
2. How many signs `#` stand in the first line, and why not one more?
3. Take the plain mean of the ten percentages. Why is it not the share of the whole genome, and is the difference large?
:::

::: exercise exr:f6-08-four-replacements {level=2 kind=context}
A colleague writes the complement without a loop. `strings.ReplaceAll(s, "A", "T")` gives back the text `s` with each A changed to T.

```go file=examples/F6/c08replace/main.go region=program
dna := "ATGCA"
dna = strings.ReplaceAll(dna, "A", "T")
dna = strings.ReplaceAll(dna, "T", "A")
dna = strings.ReplaceAll(dna, "C", "G")
dna = strings.ReplaceAll(dna, "G", "C")
```

Predict the output, line by line. What went wrong, and how could you repair it with the same tool?
:::

::: exercise exr:f6-08-how-many-texts {level=2 kind=derivation}
A protein has the amino acids $a_1, a_2, \dots, a_n$. The amino acid $a_i$ has $c_i$ codons.

1. Give a formula for the number of texts of DNA that write this protein and then a stop. Say why you may multiply.
2. Use it for `MGK`, the start of the protein of *J*. G has 4 codons and K has 2.
:::

::: exercise exr:f6-08-scissors {level=2 kind=data}
The enzyme EcoRI from *Escherichia coli* cuts DNA at each `GAATTC`, after the G. Phage lambda is a common test for it [@halford1980].

1. Why is it enough to search the strand of the file?
2. Write a program that prints the lengths of the pieces. How many pieces are there, and do they add up?
3. In a text with the four letters equally common, how many sites would you expect?
:::

::: exercise exr:f6-08-same-from-both-ends {level=2 kind=derivation}
The sequence `GAATTC` is equal to its own reverse complement. Prove that a sequence with this property has an even number of letters. Then say how many such sequences there are with 6 letters.
:::

::: exercise exr:f6-08-we-found-67-genes {level=2 kind=context}
A report says: "Our program found 67 genes in phage lambda, which is one more than the 66 that are known." Write three sentences to the author. Use at least two numbers of @sec:open-frames-in-a-virus.
:::

::: exercise exr:f6-08-read-a-stranger {level=2 kind=context}
You find this function, without a comment, in a colleague's folder.

```go file=examples/F6/c08stranger/main.go region=program
func f(s string) int {
    n := 0
    for k := 1; k < len(s); k++ {
        if s[k-1] == 'C' && s[k] == 'G' {
            n++
        }
    }
    return n
}
```

1. Follow it with `ATGCGC` on paper. What does it give back?
2. What does it count, in the words of a biologist?
3. Give it a better name and one line of comment. Does the count for the other strand differ?
:::

::: exercise exr:f6-08-two-genes-one-piece {level=2 kind=data}
The table `genes.csv` has these rows, all on the strand of the file: `nu1` from letter 191 to 736, `A` from 711 to 2636, `C` from 4418 to 5737, and `nu3` from 5132 to 5737.

1. How many letters do `nu1` and `A` share? Are they read in the same frame?
2. Answer the same questions for `C` and `nu3`. How do their proteins resemble each other?
3. Why does our program report only one open frame for `C` and `nu3`?
:::

::: exercise exr:f6-08-another-start {level=3 kind=data}
Of the 66 genes in the record, 58 begin with ATG and 8 with GTG. Change `openFrames` so that a frame may open at GTG too. Compare the four cases: with and without GTG, with a limit of 50 and of 100 codons. How many genes do you win, and how many false frames do you pay for them?
:::

::: exercise exr:f6-08-two-in-one-file {level=3 kind=context}
Many FASTA files hold more than one sequence, each with its own line that starts with `>`. What does our `readFasta` do with such a file? Write a function `readMany` that gives back a slice of structs with a name and the letters. Decide what it does with letters that come before the first name.
:::

::: exercise exr:f6-08-taste-of-a-gene {level=3 kind=data}
The amino acid leucine has six codons. Count how often the gene *J*, letters 15,505 to 18,903, uses each of them. Then explain with your counts why the other strand has so few stops there. Which other two codons must you count for a full explanation?
:::
