---
title: Open frames in a virus
---

You have 48,502 letters and no list of genes. Where would you look?

A stop codon ends a protein. So the piece that writes a protein of 300 amino acids has 300 codons in a row with no stop among them. In a text without a message, stops should turn up again and again. A long piece without one is something to look at.

A piece that starts with ATG and goes on, codon by codon, to the first stop in the same frame is an **open reading frame**. We say open frame for short. Its length is the number of codons before the stop.

By hand, take `TAAATGGCTATGTGAATGGCT` in frame 1. The codons are TAA, ATG, GCT, ATG, TGA, ATG and GCT. You walk along them with one box in your head: am I in an open frame, and where did it begin?

| Codon | What you do | Start of the open frame |
| --- | --- | --- |
| TAA | a stop, but nothing is open | none |
| ATG | open | letter 4 |
| GCT | go on | letter 4 |
| ATG | go on, a frame is open already | letter 4 |
| TGA | stop: note a frame of 3 codons | none |
| ATG | open | letter 16 |
| GCT | the text ends with no stop, so nothing is noted | letter 16 |

The table shows two decisions. The second ATG does not start a new frame, and a frame that runs into the end of the text does not count. Other programs decide in another way, so write down your rule each time you give a number. In the function an `openFrame` is a struct with two whole numbers, `start` and `codons`.

```go file=examples/F6/c08frames/frames.go region=search
// openFrames finds the open frames of one strand in one frame
// (shift 0, 1 or 2) with at least the given number of codons.
func openFrames(strand string, shift, least int) []openFrame {
    var found []openFrame
    start := -1 // -1 means that no frame is open
    for i := shift; i+3 <= len(strand); i += 3 {
        switch strand[i : i+3] {
        case "ATG":
            if start < 0 {
                start = i
            }
        case "TAA", "TAG", "TGA":
            codons := (i - start) / 3
            if start >= 0 && codons >= least {
                found = append(found, openFrame{start, codons})
            }
            start = -1
        }
    }
    return found
}
```

The box `start` is the one in your head. It holds the index where the open frame began, or -1 when none is open.

## Six readings

The program calls the function six times, three frames on the strand of the file and three on the other strand. It asks for at least 100 codons before the stop.

```text file=examples/F6/c08frames/session.txt region=run
$ go run . lambda.fasta
this  strand, frame 1:  9 found, longest 1132 codons
this  strand, frame 2: 14 found, longest  426 codons
this  strand, frame 3: 14 found, longest  853 codons
other strand, frame 1: 13 found, longest  356 codons
other strand, frame 2:  5 found, longest  564 codons
other strand, frame 3: 12 found, longest  419 codons
in all: 67
```

There are 67 long open frames, and one is far ahead of the others, with 1,132 codons. It is the gene *J*, with the 1,132 amino acids of the last section.

How good are the other 66 guesses? The public record lists 66 genes with their places. A second program, `c08genes`, looks for the long open frames that end at the stop codon of a gene.

Of the 67 frames, 46 end where a gene ends, and 21 do not. In the other direction, 19 genes of the 66 have no long open frame. Most of them are shorter than 100 codons, so our rule threw them away. A few begin with GTG in place of ATG, and we did not look for that. @fig:f6-08-open-frames shows all the frames on the map.

::: figure fig:f6-08-open-frames {fig=f6-08-open-frames width=1 alt="Six horizontal lines, one for each reading, over a scale from letter 1 to letter 48,502. Boxes on them are the 67 open frames with 100 codons or more. The 46 that end at the stop of a gene are dark, and the 21 others are white. The longest dark box is marked J. A long white box, marked 564, lies under it on the other strand."}
All open frames of the phage with 100 codons or more. The dark ones end at the stop of a gene of the record. The longest white one lies on the other strand of the gene *J*.
:::

## The shadow of a gene

The longest frame that is not a gene has 564 codons, more than all but three genes of the phage. It lies on the other strand, inside the gene *J*. Is it a gene that everyone has missed?

There is a simpler reason. The two strands are not free of each other. A stop codon on the other strand, TAA, TAG or TGA, stands opposite TTA, CTA or TCA on this strand. If the frames of the two strands have the same cuts, a stop can come there only where the gene uses one of these three codons. The gene *J* has 1,132 codons and uses these three only 5 times. Over a piece of 705 codons it uses none of them, so the other strand has no stop there. The long frame is the shadow of the gene.

So a long open frame has at least three explanations. It writes a protein, it is the shadow of a real gene, or it came about by chance.

::: check chk:f6-08-end-of-frame
An open frame starts at letter 16 of a strand and has 10 codons before the stop. At which letter does the stop codon begin, and at which letter does it end?
:::

::: check chk:f6-08-least
You lower the limit from 100 codons to 50. Do you expect to find more of the missing genes, more false frames, or both?
:::
