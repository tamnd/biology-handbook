---
title: A genome in a text file
---

What do the letters stand for? Half a page will do.

DNA is a long thread. All along it sit small flat parts called bases, and there are four kinds: A, C, G and T. A thread with its bases is a strand. In a cell two strands lie side by side, and their bases touch in pairs. The rule of the pairs is strict: A stands opposite T, and C stands opposite G [@watson1953]. So if you know one strand, you know the other. The two ends of a strand are different, and chemists call them 5' and 3' (say "five prime" and "three prime"). Cells read a strand from its 5' end to its 3' end. The two strands of a pair run in opposite directions, like the two sides of a road.

A gene is a piece of the [[dna>|DNA]] that says how to build something, most often a protein. A protein is a chain too, made of twenty kinds of links, the [[amino-acid>|amino acids]]. The cell reads the DNA of such a [[gene>]] in groups of three bases, and each group stands for one amino acid or for the word "stop". A group of three is a codon, and the list that says what each codon means is the [[genetic-code>]]. @fig:f6-08-dna-in-one-picture has the whole story on one short piece.

::: figure fig:f6-08-dna-in-one-picture {fig=f6-08-dna-in-one-picture width=1 alt="Two rows of twelve letters. The upper row reads A T G G C T T G G T A A from its 5' end on the left. The lower row has the partner of each letter and runs the other way. Four brackets mark groups of three, and arrows lead from them to three joined beads, M, A and W, and to the word stop."}
The upper strand is read from left to right in groups of three. Three codons give three amino acids, written with the letters M, A and W, and the codon TAA means stop. The lower strand has the partners and is read from right to left.
:::

All the DNA of a living thing is its genome. Here we keep one thing of it, the order of the bases on one strand, written from 5' to 3' as a row of letters. This is a **sequence as text**, and everything in this chapter is work on such texts. The field that answers questions about living things with programs that read sequences and other large sets of data is **bioinformatics**.

## The file

The command `head -3` prints the first three lines of a file. Here they are for the genome of the phage.

```text file=examples/F6/c08lambda/session.txt region=head
$ head -3 lambda.fasta
>ENA|J02459|J02459.1 Escherichia phage Lambda, complete genome.
GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTTAAGGCGTTTCCG
TTCTTCTTCGTCATAACTTAATGTTTTTATTTAAAATACCCTCTGAAAAGAAAGGAAACG
```

This is the **FASTA format**: a line that starts with the sign `>` and gives a name, and after it the letters, in as many lines as you like. It is named after a program of the 1980s that searched for similar sequences [@pearson1988], and it spread because it is plain [@cock2010]. It comes from a public archive, where J02459 is the number of its record.

The line breaks have no meaning for the virus. A codon can begin at the end of one line and go on in the next. So the first job is to sort the name from the letters and to join the lines into one text.

Do it by hand with three short lines, `>small`, `ATGC` and `GA`. You look at the first line, see the `>`, and keep the word `small` as the name. You write `ATGC` on a sheet of paper, and behind it, with no gap, `GA`. The sheet now holds `ATGCGA`, six letters. The function does the same.

```go file=examples/F6/c08lambda/fasta.go region=read
// readFasta reads a file that holds one sequence in FASTA format.
// It gives the name line and all the letters as one text.
func readFasta(file string) (name, dna string, err error) {
    f, err := os.Open(file)
    if err != nil {
        return "", "", err
    }
    defer f.Close()

    var letters strings.Builder
    lines := bufio.NewScanner(f)
    for lines.Scan() {
        line := lines.Text()
        if strings.HasPrefix(line, ">") {
            name = line[1:]
        } else {
            letters.WriteString(line)
        }
    }
    return name, letters.String(), lines.Err()
}
```

You know most of it from Chapter 7, Files and tables. `strings.HasPrefix(line, ">")` asks whether the line starts with that sign, and `line[1:]` is the line without it. The sheet of paper is new. It is the box `letters`, a `strings.Builder`: a text that grows. `WriteString` adds a piece at its end, and `String` gives back all that has been written.

Why not write `dna = dna + line`? A text in Go never changes, so each `+` copies all the letters so far into a new box. For 48,502 letters you will not notice it. For the three billion letters of a human genome you would.

The main program reads the file, prints the name and the length, and then counts. The box `others` starts with the number of all letters and loses each count.

```go file=examples/F6/c08lambda/main.go region=count
others := len(dna)
for _, letter := range []string{"A", "C", "G", "T"} {
    n := strings.Count(dna, letter)
    others -= n
    fmt.Printf("%s %6d\n", letter, n)
}
fmt.Println("other signs:", others)
```

```text file=examples/F6/c08lambda/session.txt region=run
$ go run . lambda.fasta
ENA|J02459|J02459.1 Escherichia phage Lambda, complete genome.
letters: 48502
A  12334
C  11362
G  12820
T  11986
other signs: 0
```

The four counts add up to 48,502, the length in the paper of 1982. The line `other signs: 0` matters as much as the counts. In many files of DNA you will meet the letter N, which stands for a base that the machine could not read, or small letters, or a space that someone typed.

## One A too many

A file is a text, so why not read it as one piece? The tool `os.ReadFile` gives all the bytes of a file, and `string(data)` turns them into a text. The program `c08allsigns` does this. It prints 49,375 for the length and 12,335 for the letter A.

No message came, and both numbers are wrong. The length is 873 too large: 63 signs of the name line and 810 line ends. The count of A is wrong by one, because the name line begins with ENA. An error of one in 12,334 would not make you suspicious, but a wrong length would. So always compare the length first.

::: check chk:f6-08-join
A friend writes the letters of each line with `fmt.Fprintln`, which adds a line end. Then the friend searches the new text for `ATG`. Which places will the search miss?
:::

::: check chk:f6-08-lower-case
One file has the letters `acgt` in place of `ACGT`. What do the last lines of our program print for it, and what would you change?
:::
