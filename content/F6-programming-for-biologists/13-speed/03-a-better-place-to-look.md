---
title: A better place to look
---

A seed bank keeps a hundred thousand bags of seeds. If the bags lay in one long row in the order of their arrival, you would have to walk along the row for each question. Nobody does this. The label of a bag tells you the cabinet and the drawer, and you go there at once.

The genome can be such a cabinet. Walk along it one time only, and write each word of 25 letters on a card with the place where it stands. Then a question needs no walk. The word itself says in which drawer its card lies.

You know this cabinet already. It is the map of Chapter 5, Many things. From the letters of the word, the machine works out a number, and this number is the number of the drawer. Go builds its maps in this way, and the method has the name hash table [@gerrandmaps2013]. In most cases the machine looks into one drawer, as in @fig:f6-13-drawers, whether the cabinet holds a hundred cards or a million.

::: figure fig:f6-13-drawers {fig=f6-13-drawers width=1 alt="On the left the word A C A. An arrow goes to a box with the words letters to number, and from there to drawer 5 in a cabinet of eight drawers numbered 0 to 7. The open drawer holds a card with A C A and place 4. A crossed dashed line shows a walk through all the drawers that is not needed."}
The word gives the number of its drawer. The drawer number in this drawing is made up, and the real calculation is longer. The point is that the other drawers stay closed.
:::

The function that fills the cabinet is short.

```go file=examples/F6/c13table/main.go region=table
// makeTable notes for each word of a genome the first place where
// it stands, counted from 0. All words have the same length.
func makeTable(genome string, length int) map[string]int {
    table := map[string]int{}
    for place := 0; place+length <= len(genome); place++ {
        word := genome[place : place+length]
        if _, there := table[word]; !there {
            table[word] = place
        }
    }
    return table
}
```

Try it by hand with `GATTACAGAT` and words of 3 letters. There are 8 places, from 0 to 7, but 7 cards: `GAT` stands at 0 and at 7, and the table keeps the first place. This is a choice, and it belongs in the comment. A biologist who needs all places must keep a slice for each word.

The search is now one line, `_, there := table[word]`, and a second one for the reverse complement.

```text file=examples/F6/c13table/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
835 of 1000 words found
48478 words in the table, 1608 questions
table made after 64.528ms
all done after 65.061ms
```

The answer is the same, 835. Instead of 72 million comparisons there were 1,608 questions to the map, 1,000 for the words and 608 for reverse complements. All the time went into making the table. After that, the 1,000 reads needed about half a millisecond.

The same trick finds the equal reads of @sec:count-the-steps-of-a-program. Walk along the reads once, and ask a map how often this read came before. The last line of that output said it: 1,000 questions in place of 499,500 pairs, and again 3,291.

The cabinet has its price, and the price is memory. The genome of lambda is a text of 48,502 letters, one byte each. The table has 48,478 cards, and each needs at least 24 bytes: 16 for the box of the word and 8 for the place. For the human genome this makes more than 70 GB, too much for most computers. So the programs that biologists use for this work keep the genome in a cleverer order. BWA is one of them, and it needs about 2.3 GB for a human genome [@li2009]. You do not need to write such a program. But now you know what its "index" is for, and why it is made once and then kept.

## A list in order

There is a second way that needs no cabinet. Think of a word in a printed dictionary. You open the book in the middle. The word stands later in the alphabet, so you forget the first half and open the second half in its middle. Soon one page is left. @fig:f6-13-halving does it with seven cards.

::: definition def:f6-13-binary-search (Binary search)
A **binary search** looks for a value in a sorted list. It compares the value with the middle of the list, keeps the half in which the value can still be, and repeats this until it finds the value or nothing is left.
:::

::: figure fig:f6-13-halving {fig=f6-13-halving width=1 alt="Three rows of the same seven cards in order: AC, CA, CC, GT, TA, TG, TT. In the first row the middle card GT is marked, and the word TA stands later. In the second row the first four cards are grey and TG is marked, and TA stands earlier. In the third row only TA is left and it fits."}
The search for `TA` in a sorted list of seven words. Look 1 leaves three cards, and look 2 leaves one. Look 3 finds it.
:::

```go file=examples/F6/c13halve/main.go region=halve
// findSorted looks for a word in a list that stands in order.
func findSorted(list []string, word string) (ok bool, looks int) {
    low, high := 0, len(list) // the word can only be in this part
    for low < high {
        middle := (low + high) / 2
        looks++
        if list[middle] == word {
            return true, looks
        }
        if list[middle] < word {
            low = middle + 1 // go on in the upper half
        } else {
            high = middle // go on in the lower half
        }
    }
    return false, looks
}
```

The words from `low` up to the one before `high` are those that are still in the game. Go compares texts in the order of the alphabet with `<`, as Chapter 5 did when it sorted names. In the picture they close in on `TA`.

Each look halves the list. So 48,478 words need at most 16 looks, because 2 multiplied by itself 16 times is 65,536, and that is more than the list has. Our program needed 24,260 looks for all reads, and never more than 16 for one word. If the list were twice as long, there would be one look more. @fig:f6-13-growth puts the three methods side by side.

::: figure fig:f6-13-growth {fig=f6-13-growth width=1 alt="A graph with logarithmic axes. Across: letters of the genome, 1,000 to 1,000,000. Up: steps for one word. The line for the walk rises from 1,311 to 1,333,320. The line for the sorted list goes from 10 to 20 and looks almost flat. The line for the map stays at 1."}
Steps for one word that is not in the genome, in random genomes of four lengths. A walk compares letters, a sorted list compares words, and a map asks once.
:::

This is a count from a program with random letters. When the genome is a thousand times longer, the walk needs a thousand times more steps, and the sorted list needs ten steps more.

## The lab: a watch and a pile of cards

::: lab lab:f6-13-pile-of-cards (Find a name in a pile of cards) {kind=home kit=kitchen hazard=0 minutes=40 replicates=8 people=none control="the pile in mixed order, searched from the top"}
*Question.* How much faster do you find a name in a sorted pile than in a mixed one, and does the sorting pay?

*Your prediction.* Write down the mean number of cards that you will turn over in each pile.

::: safety
Cut the cards with blunt scissors, on a table and away from small children. Nothing else in this lab can hurt you.
:::

*You need.* Four sheets of paper, scissors, a pencil, and a watch that shows seconds.

*Steps.*

1. Cut 32 cards of the same size. Write the name of one plant or animal on each, all different. Write the same 32 names on a list too, and give them the numbers 1 to 32.
2. Mix the cards and put them in a pile, face down.
3. Close your eyes and put the pencil on the list. The name that it touches is the one to find.
4. Start the watch. Turn the cards over from the top, one after the other, until the name is there. Write down the cards that you turned and the seconds. Keep the order of the pile, and do this for 8 names.
5. Now sort the cards by the alphabet, with the watch running. Write down the time of sorting.
6. Lay the cards in a row, face down. Find 8 names by binary search: turn the middle card, decide which half is left, and go on. Write down the looks and the seconds again.

| Name | Mixed: cards | Mixed: s | Sorted: looks | Sorted: s |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 to 8 | | | | |
| Mean | | | | |

*Analysis.* In theory a mixed pile needs 16.5 cards on average, and a sorted row at most 6 looks. How near are you? Take the mean time saved for one name. How many names must you look for before the time of sorting is paid back?

*What could be wrong.* You remember where a card was, and a machine does not. One look in a binary search takes longer than one card of the pile, because you must work out the middle. That is a constant factor, and it can win when the pile is small.

*Cleaning.* Keep the cards for a second round, or put them with the waste paper.

*Next.* Do it again with 8 cards. Is the sorted row still faster?
:::

::: check chk:f6-13-price-of-order
You must look for one word in one genome, one time only. Would you make the table first? Compare the steps.
:::
