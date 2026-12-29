---
title: Three letters at a time
---

A word game: read `THEFATCATSATANDATE` in groups of three from the first letter. You get THE FAT CAT SAT AND ATE. Begin at the second letter, and you get HEF ATC ATS ATA NDA. DNA has no spaces either. In 1961 Francis Crick, Sydney Brenner and co-workers added and removed single bases in a gene of another phage. One base more spoiled the message, and three more often let it come right again. So they concluded that the message is read three letters at a time from a fixed start [@crick1961].

A way of cutting a strand into groups of three is a **reading frame**. There are three on one strand, because a start at the fourth letter gives the same cuts as a start at the first. The other strand has three more. @fig:f6-08-three-frames shows the first letters of the gene *J*, which holds the plan for the tip of the tail, cut in three ways.

::: figure fig:f6-08-three-frames {fig=f6-08-three-frames width=1 alt="The same fifteen letters of DNA in three rows. In frame one the cuts are ATG GGT AAA GGA AGC, with the letters M G K G S. In frame two they are TGG GTA AAG GAA, with W V K E. In frame three they are GGG TAA AGG AAG, with G, a stop sign, R and K."}
One text, three frames. Only one of them is read as a protein in the cell. The star stands for a codon that means stop.
:::

## The table of codons

Each of the three places of a codon can hold four letters, so there are $4 \times 4 \times 4 = 64$ codons. Of these, 61 stand for an amino acid and 3 mean stop: TAA, TAG and TGA. Each amino acid has a letter, and ATG stands for M, methionine, which is also the usual first link of a protein. In a drawing the table is often a wheel, as on the left of @fig:f6-08-codon-wheel. In a program it is a map from a codon to its meaning.

::: figure fig:f6-08-codon-wheel {fig=f6-08-codon-wheel width=1 alt="On the left a wheel with four rings. From the inside out they give the first, second and third letter of a codon, and then the letter of the amino acid, or a star for stop. The path A, T, G to the letter M is marked. On the right a card named table has rows such as ATG M and TAA star."}
The code as a wheel and as a map. On the wheel, begin in the middle and go outwards: first, second and third letter, then the meaning. In the map the program asks for `table["ATG"]` and gets `'M'`.
:::

In 64 typed lines one slip would be hard to see. The program below holds only the 64 meanings, in the order of the wheel, and three loops inside each other make the codons in the same order. The innermost loop runs fastest, so the first codons are TTT, TTC, TTA, TTG and TCT.

```go file=examples/F6/c08codons/codon.go region=table
// meanings holds one letter for each of the 64 codons, in the
// order TTT, TTC, TTA, TTG, TCT and so on. The star is a stop.
const meanings = "FFLLSSSSYY**CC*W" +
    "LLLLPPPPHHQQRRRR" +
    "IIIMTTTTNNKKSSRR" +
    "VVVVAAAADDEEGGGG"

// codonTable builds the map from a codon to its meaning.
func codonTable() map[string]byte {
    table := make(map[string]byte)
    letters := []string{"T", "C", "A", "G"}
    for _, first := range letters {
        for _, second := range letters {
            for _, third := range letters {
                codon := first + second + third
                table[codon] = meanings[len(table)]
            }
        }
    }
    return table
}
```

The index `len(table)` is a small trick. The map is empty at first, so the first codon gets the meaning with index 0, the next one that with index 1, and so on.

Now the translation. The finger starts at index 0 and jumps by three.

```go file=examples/F6/c08codons/codon.go region=translate
// translate reads dna in steps of three from its first letter and
// writes one letter for each codon, X for a codon it cannot read.
func translate(dna string, table map[string]byte) string {
    var protein strings.Builder
    for i := 0; i+3 <= len(dna); i += 3 {
        meaning, ok := table[dna[i:i+3]]
        if !ok {
            meaning = 'X'
        }
        protein.WriteByte(meaning)
    }
    return protein.String()
}
```

The condition `i+3 <= len(dna)` stops the loop before a rest of one or two letters. The question `ok` is there for a codon with an N in it, which is not in the table.

## The first line of a protein

The record of the phage says that the gene *J* begins at letter 15,505. The program takes 60 letters from there and translates them in three frames.

```go file=examples/F6/c08codons/main.go region=frames
for shift := range 3 {
    start := first - 1 + shift
    piece := dna[start : start+60]
    fmt.Printf("from letter %d: %s\n",
        start+1, translate(piece, table))
}
```

```text file=examples/F6/c08codons/session.txt region=run
$ go run . lambda.fasta 15505
from letter 15505: MGKGSSKGHTPREAKDNLKS
from letter 15506: WVKEAVRGIPRAKRRTT*SP
from letter 15507: G*RKQ*GAYPARSEGQPEVH
```

The first line is the beginning of the protein at the tip of the tail. It has 1,132 amino acids, and the first twenty in the public collection of proteins are the ones on your screen [@uniprotp03749]. The third line has two stars in it, so no cell could make a long protein in that frame.

Look at `first - 1 + shift`. The record counts from 1 and Go counts from 0. If you forget the `- 1`, no error comes. You get the second line and believe it is the first. A shift by one letter is the most common fault in programs about sequences. The defence is a known answer: does the protein begin with M, and is there no star before the end?

We tested the table on all 66 genes of the record, and it gives the proteins that stand there. A few living things and the mitochondria in your cells read some codons in another way [@barrell1979], so ask which table belongs to your sequence.

::: simulation sim:f6-08-codons (A gene goes in, a protein comes out) {sim=codons}
The program `codons` reads one short gene of phage lambda with 201 letters [@sanger1982]. It goes from codon to codon and writes the amino acid of each one. The result is a protein of 66 amino acids, and the last codon is a stop. The program also makes the reverse complement and reads both strands with a shift of 0, 1 and 2 letters. The other five ways to read the gene have from 1 to 5 stops each, so none of them is open from end to end. The program prints the table of the 64 codons: 61 stand for the 20 amino acids and 3 are stops. The gene uses 37 of the 64. The reverse complement of the reverse complement is the strand again. There is no chance in this program. It writes its tables to `sims/F6/codons/out/`.

*What it leaves out.* A cell does not start at the first letter of a file. It needs signs in the DNA that say where a gene starts. The program knows only the standard code, and some living things read a few codons in another way.

*What to change.* In the folder `sims`, run `go run ./F6/codons -change 4T`. A T now stands at letter 4, the second codon GAA has become TAA, and the protein ends after 1 amino acid. With `-change 6G` the codon becomes GAG, and the protein stays the same. Then run it with `-lose 10`, so that the letter at place 10 is gone. Before you look, say which amino acids stay as they were.
:::

## Can you go back?

If a protein starts with `MGK`, which letters wrote it? For G the wheel offers GGT, GGC, GGA and GGG. It cannot be otherwise.

::: proposition prop:f6-08-code-not-injective (Two codons with one meaning)
A table gives each of the 64 codons one of 21 meanings, the 20 amino acids and stop. Then at least two different codons have the same meaning. So a row of meanings does not always tell which codons wrote it.
:::

::: proof
Put 21 boxes on a table, one for each meaning, and drop each of the 64 codons into the box of its meaning. If each box held at most one codon, there would be at most 21 codons. There are 64, so at least one box holds two or more. The codons in this box are different and have the same meaning, so this meaning can be written with either of them.
:::

In the code of life 61 codons share 20 amino acids. So a computer can go from DNA to protein without any doubt, and it cannot go back.

::: check chk:f6-08-three-frames
Write the codons of `ATGGCTTGGTAA` in frame 2 and in frame 3. How many whole codons does each have?
:::

::: check chk:f6-08-ways-to-write
How many different texts of DNA give the protein `MW` and then a stop?
:::
