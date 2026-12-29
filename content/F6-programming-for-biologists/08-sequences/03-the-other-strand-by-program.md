---
title: The other strand, by program
---

The first twelve letters of the phage are special. In the particle they have no partners: at each end of the long molecule one strand sticks out by twelve bases [@wu1971]. On the strand of our file these are `GGGCGGCGACCT`. When the DNA has entered the cell, the two ends find each other, pair up, and the thread closes into a ring [@casjens2015]. So the twelve letters that stick out at the other end must be partners of these twelve. Which letters are they?

Work it out on paper with a shorter piece, `ATGCA`. Write the partner under each letter, A under T, T under A, C under G and G under C. You get `TACGT`. But the other strand runs from right to left, so its 5' end is under the last letter of the first. Read it from there, and you get `TGCAT`. So swap each letter for its partner, and turn the row round. The result is the **reverse complement**, the other strand as a cell would read it.

The pairs of letters go into a map. A letter that is not in the map gives an error value, so that an N in a file is not passed over in silence.

For the turning, the program must fill a row from its far end. A text cannot be changed letter by letter, but a slice can. A `[]byte` is a slice in which each box holds one letter as a number. `make([]byte, len(dna))` makes a row of empty boxes, one for each letter, and at the end `string(other)` turns the row into a text.

```go file=examples/F6/c08reverse/strand.go region=reverse
// pairs gives the letter that pairs with each letter.
var pairs = map[byte]byte{'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}

// reverseComplement gives the other strand, read from its 5' end.
func reverseComplement(dna string) (string, error) {
    other := make([]byte, len(dna))
    for i := range len(dna) {
        partner, ok := pairs[dna[i]]
        if !ok {
            return "", fmt.Errorf("no partner for %q", dna[i])
        }
        other[len(dna)-1-i] = partner
    }
    return string(other), nil
}
```

The line that does the turning is `other[len(dna)-1-i] = partner`. For five letters `len(dna)-1` is 4, so round 0 writes into box 4 and the last round into box 0, as in @fig:f6-08-reverse-strip.

::: mechanism mech:f6-08-turn (One finger to the right, one to the left)
1. The finger `i` is at index 0, on an A. The partner T goes into box 4, the last one.
2. At index 1 is a T, and its partner A goes into box 3.
3. At index 2 is a G, and C goes into box 2.
4. At index 3 is a C, and G goes into box 1.
5. At index 4 is an A, and T goes into box 0.
6. The loop ends. From box 0 to box 4 the row says `TGCAT`.

::: figure fig:f6-08-reverse-strip {fig=f6-08-reverse-strip width=1 alt="Six panels, one for each step. Each shows the row A T G C A and under it a row of five boxes named other, with the numbers 0 to 4. A finger walks along the upper row from left to right, and the partners fill the boxes from 4 down to 0."}
The row `other` fills from the right while the finger walks to the right.
:::
:::

Here are the two ends of the phage, and our five letters.

```text file=examples/F6/c08reverse/session.txt region=run
$ go run . GGGCGGCGACCT
this strand:  5' GGGCGGCGACCT 3'
other strand: 5' AGGTCGCCGCCC 3'
$ go run . ATGCA
this strand:  5' ATGCA 3'
other strand: 5' TGCAT 3'
```

So the other end of the molecule sticks out with `AGGTCGCCGCCC`. Lay the two under each other in opposite directions, and each G meets a C and each A meets a T. This is how the ring closes.

## A test that a wrong program passes

Leave out the turning. The line then reads `other[i] = partner`, and for `ATGCA` the program prints `TACGT` without a word. How do you find such a fault? With tests, as in Chapter 6. One test compares with the answer that you worked out by hand, `TGCAT`. Another one uses a rule: the other strand of the other strand is the first strand again. This loop tries the rule on four texts.

```go file=examples/F6/c08reverse/main_test.go region=rule
for _, dna := range []string{"", "A", "ATGCA", "GGGCGGCG"} {
    once, _ := reverseComplement(dna)
    twice, _ := reverseComplement(once)
    if twice != dna {
        t.Errorf("%q came back as %q", dna, twice)
    }
}
```

Run both tests on the wrong program:

```text file=examples/F6/c08forward/session.txt region=test
$ go test 2>&1 | head -3
--- FAIL: TestKnownAnswer (0.00s)
    main_test.go:8: got "TACGT", <nil>, want TGCAT
FAIL
```

Only the first test complains. The rule holds for the wrong program too, because a swap done twice also gives the start. So put at least one known answer beside a rule, and one that is not the same from both ends.

That the rule holds for each sequence, and not only for the four in the test, can be proved. Let $L$ be the number of letters.

::: proposition prop:f6-08-reverse-complement-twice (Twice gives the start)
Let the letters of a sequence be A, C, G and T, and let the complement swap A with T and C with G. Then the reverse complement of the reverse complement of a sequence is the sequence itself.
:::

::: proof
Take a sequence of $L$ letters and count its places from 1. The reverse complement has at the place $i$ the partner of the letter at the place $L + 1 - i$. Do this twice. Now at the place $i$ stands the partner of the partner of the letter at the place $L + 1 - (L + 1 - i) = i$. The partner of the partner is the letter itself, because A and T swap, and C and G swap. This holds for each place, and the length has not changed.
:::

::: check chk:f6-08-by-hand
Write the reverse complement of `GATTACA` by hand. Then check your result with the rule.
:::

::: check chk:f6-08-good-known-answer
A student tests `reverseComplement` with one known answer: `GAATTC` must give `GAATTC`. Which fault would this test find, and is it a good choice?
:::
