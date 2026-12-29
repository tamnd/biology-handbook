---
title: A rule for every input
---

Four ponds, and in one of them there may be newts. Animals leave traces of their DNA in the water, and a sample of the water can tell who lives there: for bullfrogs in France this found the animal in more ponds than watching did [@dejean2012]. A machine reads the DNA of the four samples together. To keep them apart, each sample gets a *tag* first, a short piece of made DNA with letters of its own [@hamady2008].

Here are four tags of six letters: AAGAGG for pond 1, CCAATC for pond 2, CGCATT for pond 3, ACCGAA for pond 4. Now the machine gives you a piece that begins with CCAATT. No pond has this tag. One letter was read wrongly. Which pond was it?

You compare place by place. CCAATT and CCAATC differ in one place. CCAATT and CGCATT differ in two. Pond 2 is the likely one.

The **Hamming distance** of two sequences of the same length is the number of places where their letters differ. It is named after Richard Hamming, who used it in 1950 to find and correct errors in messages [@hamming1950].

```go file=examples/F6/c06tags/main.go region=distance
// hammingDistance gives the number of places where x and y have
// different letters. The two must have the same length.
func hammingDistance(x, y string) (int, error) {
    if len(x) != len(y) {
        return 0, fmt.Errorf("%q and %q differ in length", x, y)
    }
    places := 0
    for i := range len(x) {
        if x[i] != y[i] {
            places++
        }
    }
    return places, nil
}
```

The function refuses two sequences of different lengths, because then nobody can say which place belongs to which. The program compares three pieces with the four tags: a clean one, one with a wrong letter, and one with two:

```text file=examples/F6/c06tags/session.txt region=run
$ go run .
CCAATC:  5  0  3  5
CCAATT:  5  1  2  5
CCCATT:  5  2  1  4
```

CCAATT is at distance 1 from pond 2 and at least 2 from the others, so it goes home. CCCATT has two wrong letters. It is at distance 2 from its own pond and at distance 1 from pond 3. It would be put into the wrong pond.

## What must always hold

What do you know about *each* distance, before you know its value? Two different tags are never at distance 0. The way from x to y is as long as the way back. And a detour over a third sequence is never shorter than the direct way. @fig:f6-06-triangle shows the last one with three words.

::: figure fig:f6-06-triangle {fig=f6-06-triangle width=0.8 alt="A triangle with a word of three letters at each corner: ATG at the lower left, ACG at the top, GCT at the lower right. The number of changed places stands on each side: 1 between ATG and ACG, 2 between ACG and GCT, 3 between ATG and GCT. The direct side is drawn thick. Under the triangle stands 3 is at most 1 + 2."}
From ATG to GCT directly, or over ACG. The detour costs at least as many changed letters as the direct way.
:::

::: proposition prop:f6-06-differences-distance (The number of differences is a distance)
Let $d(x, y)$ be the number of places where two sequences $x$ and $y$ of equal length differ. Then for all sequences $x$, $y$ and $z$ of this length:

1. $d(x, y) = 0$ only when $x = y$;
2. $d(x, y) = d(y, x)$;
3. $d(x, z) \le d(x, y) + d(y, z)$.
:::

::: proof
If no place differs, both sequences have the same letter at each place, so they are the same sequence. The question "do the two letters differ here?" has the same answer in both orders, which gives the second line. For the third, take a place where $x$ and $z$ differ. The letter of $y$ at this place cannot be equal to both. So $y$ differs there from $x$ or from $z$, and the place is counted at least once on the right side. This holds for each place that is counted on the left side.
:::

Now see what the third line does for the ponds. Any two of our tags are at distance 3 or more. If one letter of a piece is wrong, it is at distance 1 from its own tag $x$. For the tag $z$ of another pond, the distance from $x$ to $z$ is at most 1 plus the distance from the piece to $z$. So the piece is at least 2 away from each other tag. One wrong letter never sends a piece into the wrong pond. Biologists who mark hundreds of samples choose their tags by this rule [@hamady2008].

## Let the machine try them all

The proposition says nothing about your program, which may have a slip. So test the program against the rule. A **property test** checks a rule that must hold for every input, and it does so on many inputs that the machine makes itself. You need no known answers, and so you can take thousands of cases.

Which inputs? DNA words of three letters are a good set, because there are only 64 of them, the codons. A small function `allCodons` writes them down with three loops, one inside another. A second helper, `distance`, calls `hammingDistance` and ends the test if there is an error. Both are in the folder of this program. Then the test goes through all codons:

```go file=examples/F6/c06tags/main_test.go region=rules
func TestDistanceRules(t *testing.T) {
    codons := allCodons()
    for _, x := range codons {
        for _, y := range codons {
            xy := distance(t, x, y)
            if (xy == 0) != (x == y) {
                t.Fatalf("%s and %s: distance %d", x, y, xy)
            }
            if xy != distance(t, y, x) {
                t.Fatalf("%s and %s: order matters", x, y)
            }
            for _, z := range codons {
                if distance(t, x, z) > xy+distance(t, y, z) {
                    t.Fatalf("detour %s, %s, %s", x, y, z)
                }
            }
        }
    }
}
```

The two loops outside give 64 times 64 = 4,096 pairs, and the loop inside gives 64 times 64 times 64 = 262,144 detours. The line with `(xy == 0) != (x == y)` says: these two must be both true or both false. @fig:f6-06-codon-square shows all the pairs at once.

::: figure fig:f6-06-codon-square {fig=f6-06-codon-square width=0.9 alt="A square of 64 rows and 64 columns, one for each codon from AAA to TTT in the order of the alphabet. The colour of each small square gives the distance of the two codons, from white for 0 to dark for 3. A white line runs along the diagonal from the upper left to the lower right, where each codon meets itself. The picture is the same on both sides of the diagonal. Blocks of 16 and blocks of 4 repeat the same pattern in small."}
The Hamming distance of each codon to each other one. The white diagonal is the first rule: distance 0 only to itself. The two halves mirror each other, and this is the second rule.
:::

The test passes, and it takes a fraction of a second. Does such a test find anything? Plant a slip and see. Let the loop of `hammingDistance` begin at `i := 1`, which passes over the first letter. The first two lines of the answer are enough:

```text file=examples/F6/c06tags/session.txt region=rules-fail
$ go test -run TestDistanceRules | head -2
--- FAIL: TestDistanceRules (0.00s)
    main_test.go:51: AAA and CAA: distance 0
```

You did not think of the pair AAA and CAA. The machine came upon it.

A rule cannot do everything. A function that gives twice the right distance keeps all three rules. So use both: a few known answers that fix the size, and rules that watch over all the rest. Chapter 11, Dice, lets chance choose the inputs when there are too many to try them all.

**One line to change.** Make `hammingDistance` return `2 * places`. Which tests of the folder fail, and which pass?

::: check chk:f6-06-rule-for-share
Find two rules that `gcFraction` must keep for each piece of DNA. One could be about the size of the answer, another about the order of the letters.
:::
