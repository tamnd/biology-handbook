---
title: A table of test cases
---

Here is the answer to your first prediction. Someone writes the switch of `gcFraction` and types `'G', 'A'` where `'G', 'C'` belongs. The function now counts the wrong letters. You run the test with TCGA from @sec:a-known-answer-first, and it prints PASS.

TCGA has one of each letter, so any two letters make a half. The answer was right for a wrong reason.

So which cases do you need? Look for three kinds:

- the usual, a case or two from the middle, such as TTAGGG. The *telomeres*, which are the ends of our chromosomes, carry these six letters again and again, and so do those of all 91 species with a backbone that one study looked at [@meyne1989]. Three of six are G or C;
- the edges, where a value is as small or as large as it can be. A cell reads the DNA of a gene in words of three letters, the *codons*. TAA is a word that ends a protein, and it has no G or C at all. GCC is a word for alanine, one of the building blocks of proteins, and it has nothing else;
- what must be refused: an empty text, a letter N for a base that nobody could read, and the letter U of RNA.

You could write one test function for each case. But the cases differ only in three things: a name, the letters, and the wanted share. That is a table, and since Chapter 5 you know how to write one: a slice of structs.

```go file=examples/F6/c06cases/main_test.go region=table
// shareCase is one row of the table: a name, the letters, and the
// share of G and C that we counted by hand.
type shareCase struct {
    name string
    dna  string
    want float64
}

func TestGCFractionTable(t *testing.T) {
    cases := []shareCase{
        {"start codon", "ATG", 1.0 / 3},
        {"stop codon", "TAA", 0},
        {"codon of alanine", "GCC", 1},
        {"telomere", "TTAGGG", 0.5},
    }
    for _, c := range cases {
        t.Run(c.name, func(t *testing.T) {
            got, err := gcFraction(c.dna)
            if err != nil {
                t.Fatalf("%s gives an error: %v", c.dna, err)
            }
            if math.Abs(got-c.want) > 1e-9 {
                t.Errorf("%s: got %.3f, want %.3f",
                    c.dna, got, c.want)
            }
        })
    }
}
```

One piece is new. `t.Run` gives each case a small test of its own. It gets the name of the case and a function without a name, written on the spot, that says what to do with it. For today, copy the form of that line.

The comparison is new too. One third has no exact form in the machine, so the test does not ask for equality. It asks whether the distance between the two numbers is smaller than `1e-9`, which is one billionth.

Now run the table on the function with the wrong letters. The part `| head -9` hands the output to a small program of the shell that shows only the first nine lines:

```text file=examples/F6/c06cases/session.txt region=table-fails
$ go test | head -9
--- FAIL: TestGCFractionTable (0.00s)
    --- FAIL: TestGCFractionTable/start_codon (0.00s)
        main_test.go:31: ATG: got 0.667, want 0.333
    --- FAIL: TestGCFractionTable/stop_codon (0.00s)
        main_test.go:31: TAA: got 0.667, want 0.000
    --- FAIL: TestGCFractionTable/codon_of_alanine (0.00s)
        main_test.go:31: GCC: got 0.333, want 1.000
    --- FAIL: TestGCFractionTable/telomere (0.00s)
        main_test.go:31: TTAGGG: got 0.667, want 0.500
```

TCGA passed, and all four rows of the table fail. The stop codon gives 0.667: two of three letters were counted, and TAA has two A's. The codon of alanine gives 0.333: the G was counted, and the two C's were not. Four failures side by side lead you to the letters A and C.

A single row can still be blind to a fault, as TCGA was. So the rows should differ from each other as much as they can.

## Test the refusals too

A function that must say no needs a test for the no. Here the test fails when the function gives a number:

```go file=examples/F6/c06cases/main_test.go region=refuse
func TestGCFractionRefuses(t *testing.T) {
    for _, dna := range []string{"", "GATNACA", "GAUUACA"} {
        got, err := gcFraction(dna)
        if err == nil {
            t.Errorf("%q: got %g, want an error", dna, got)
        }
    }
}
```

GAUUACA is a piece of RNA, where U stands in place of T. Whether `gcFraction` should accept it is for you to decide. The test writes the decision down, so that nobody changes it by accident.

**One line to change.** Add the row `{"cut site of Taq I", "TCGA", 0.5}` to the table. Which of the two functions, the right one and the one with the slip, passes this row?

::: check chk:f6-06-blind-case
A slip makes the function count C and T in place of G and C. Which rows of the table, ATG, TAA, GCC and TTAGGG, fail, and what do they give?
:::

::: check chk:f6-06-edges-of-warmth
Choose four cases for a table of `degreeDays` with the base 10. One of them has a temperature of exactly 10. Give the wanted answer for each.
:::
