---
title: What tests cannot show
---

A river looks empty from the bridge. You put a net into it at three places and catch nothing. Do you write "there are no fish in this river"? You write: no fish at these three places, with this net, on this day. A test that passes is such a net. It shows that the program gave the right answer for these inputs.

## The input that nobody thought of

A colleague gives you a short function for the share of G and C, with a test for TCGA, TAA and GCC. All pass.

```go file=examples/F6/c06silent/main.go region=share
// gcShare gives the share of G and C among the letters of s.
func gcShare(s string) float64 {
    count := 0
    for i := range len(s) {
        if s[i] == 'G' || s[i] == 'C' {
            count++
        }
    }
    return float64(count) / float64(len(s))
}
```

You use it on a piece of maize DNA. The files of whole genomes often come with some letters written small: the small letters mark repeats, pieces that occur many times in the genome, and they are bases like all others [@ucschg38]. In maize, nearly 85 percent of the genome is made of mobile pieces that have copied themselves again and again [@schnable2009]. So there may be many small letters. Here is the same made-up piece, once as ACGCGTGGCATA and once with its second half marked as a repeat, ACGCGTggcata:

```text file=examples/F6/c06silent/session.txt region=run
$ go run .
0.5833333333333334
0.3333333333333333
```

The DNA is the same, and the answers are 0.58 and 0.33. For this function a small `g` is not a G. No message, no failed test, and two numbers that both look possible. The function `gcFraction` of Chapter 4 does better: it refuses the small letter and names its place.

Could we not test all inputs? For codons we did. But the number of DNA words grows by a factor of 4 with each letter. There are about $1.2 \times 10^{18}$ words of 30 letters. A machine that tests a billion words in each second would need more than 36 years for them, and 30 letters are a short piece of DNA. For all that is longer, a test is a sample, and you know from F4 what a sample can say and what not.

## The mistake that the test shares

Think back to the yeast. Suppose that you believe that 1 part and 9 parts make a dilution of 9. Then you write 9 into the function, and you also work out the wanted answer with 9. The test passes, and a tenth of your cells is still missing. A test compares two things that you made. When both come from the same misunderstanding, they agree.

The cure is an answer from somewhere else: a worked example in a book, a sample that another laboratory has measured, or a colleague who works it out without looking at yours.

## The question that was not asked

A test asks whether the function does what you wanted. It does not ask whether you wanted the right thing. If half of the yeast cells were dead and you counted them all, then each test passes, and the number does not answer the question "how many can still divide?". This part belongs to the design of the experiment.

## A second pair of eyes

Go comes with one more helper. The command `go vet` reads your program without running it, and it points to lines that the compiler accepts but that look like a mistake. Here is a line with one: `fmt.Printf("%d percent\n", 100*gcShare("TCGA"))`. The place holder `%d` is for whole numbers, and the value is a `float64`. The program runs all the same and prints `%!d(float64=50) percent`. This is what `go vet` says about it:

```text file=examples/F6/c06silent/session.txt region=vet
$ go vet
main.go:16:14: fmt.Printf format %d has arg 100 * gcShare("TCGA") of wrong type float64
```

The makers of `go vet` say themselves that it goes by signs: not each report is a real problem, and it does not find all of them [@govet2026]. Run it before you share a program.

So is it worth testing, when so much stays open? Yes: each test that you keep closes one hole. What stays open, you say openly: "Tested on six known pieces, capitals only."

::: check chk:f6-06-three-holes
Sort these three into the kinds of this section. (a) A program for body masses was never tried on a table with an empty cell. (b) The writer took a hen's egg for \qty{60}{mg}, in the function and in the test. (c) A program gives the mean number of eggs correctly, but the question was how many nests had no egg.
:::
