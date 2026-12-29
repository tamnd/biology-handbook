---
title: Four lines for each read
---

A thousand little pieces of a virus lie in one file, and so do a thousand rows of doubts. How do you write them down, so that no doubt loses its letter? The file `lambda-reads.fastq` uses four lines for each read. @fig:f6-09-four-lines shows the start of the read from the opening story.

::: figure fig:f6-09-four-lines {fig=f6-09-four-lines width=1 alt="Four rows on a sheet. Row 1, the name @SRR22857920.64 64/2. Row 2, twenty letters, G C T G C A T T C T G C G G T A A G C A. Row 3, a plus sign. Row 4, twenty signs, > > A 1 A 1 D F F F @ B 1 A E 1 F 1 A 1. A frame joins the fourth letter, G, with the fourth sign, 1."}
Read 64, the first 20 of its 154 letters. Line 4 has one sign for each letter of line 2, in the same order, so the fourth sign belongs to the fourth letter.
:::

This is the **FASTQ format**, a text file with four lines for each read. The Q stands for quality, and the rest comes from the FASTA format of Chapter 8. The name line of our file holds the number of the public record and the number of the read, and `/2` says that the read comes from the second end of its piece.

## By hand

Take a pencil and a file with two tiny reads, an example with made-up letters.

`@first`, `GAT`, `+`, `II5`, `@second`, `CC`, `+`, `I+`

You read four lines and put them on one card. Before you go on, you check the card. Does line 1 start with `@`? Does line 3 start with `+`? Are lines 2 and 4 of equal length? Both cards pass. Then you look for more lines, find none, and stop.

## The program

The card is a struct with three texts. The function `nextRead` fills one card at a time.

```go file=examples/F6/c09count/main.go region=next
// read holds one sequencing read of a FASTQ file.
type read struct {
    name, letters, scores string
}

// nextRead takes the next four lines of the file. The answer false
// means that the file has no more reads.
func nextRead(lines *bufio.Scanner) (read, bool, error) {
    var four []string
    for len(four) < 4 && lines.Scan() {
        four = append(four, lines.Text())
    }
    if len(four) == 0 {
        return read{}, false, lines.Err()
    }
    good := len(four) == 4 && strings.HasPrefix(four[0], "@") &&
        strings.HasPrefix(four[2], "+") &&
        len(four[1]) == len(four[3])
    if !good {
        return read{}, false, fmt.Errorf("broken read: %q", four[0])
    }
    return read{four[0], four[1], four[3]}, true, nil
}
```

The box `lines` is a scanner, as in Chapter 7, Files and tables. It remembers its place in the file. Follow the call for the second card.

| Line | What the machine does | What the boxes hold now |
| --- | --- | --- |
| `var four []string` | makes an empty slice | `four` is empty |
| `for len(four) < 4 && lines.Scan()` | takes a line while fewer than four are in the slice | `@second`, then `CC`, `+`, `I+` |
| `good := ...` | makes the three checks | `good` is `true` |
| `return read{four[0], four[1], four[3]}, true, nil` | gives the card, the word `true`, and no error | the plus line is left out |

At the third call `lines.Scan()` answers `false` at once, and so does the function: no more reads. A file that ends in the middle of a card gives an error with the name of that card.

The function `main` calls `nextRead` until it answers `false`, and counts the reads and the letters.

```text file=examples/F6/c09count/session.txt region=run
$ go run . lambda-reads.fastq
1000 reads
154000 letters
```

The genome of the virus has 48,502 letters. If the pieces lay evenly, each letter of the virus would be read about three times.

**One line to change.** Write `len(four) < 3` in the loop. What does the first card hold, and what does the program say?

## The sign that stands in two places

Each name starts with `@`. So why not count the lines that start with `@`? The program `c09atsign` does it with one short loop.

```text file=examples/F6/c09atsign/session.txt region=run
$ go run . lambda-reads.fastq
1001 reads
```

That is one read too many, and no message. The shell can show the guilty line. The first part of the command prints the lines that start with `@`, with their numbers. The second part leaves out the names, which hold `SRR`.

```text file=examples/F6/c09atsign/session.txt region=which
$ grep -n '^@' lambda-reads.fastq | grep -v SRR | cut -c 1-40
3344:@BBBBBBFFFFFG4AFGFGGGGGGGHHFHHHHHHH
```

::: pitfall pit:f6-09-count-the-names (Do not count reads by their first sign)
The sign `@` is also one of the signs of the score line, and there it may stand anywhere, also at the start [@cock2010]. A program that searches for `@` takes such a line for a name. Count lines and divide by four, or read four lines at a time and check each card.
:::

Line 3,344 is the fourth line of read 836, because 4 times 836 is 3,344. In a file with a hundred million reads such a fault could invent a hundred thousand reads that no living thing ever had.

::: check chk:f6-09-unequal
In a card line 2 has 154 letters and line 4 has 153 signs. Why must the program stop here, when it could guess the last sign?
:::
