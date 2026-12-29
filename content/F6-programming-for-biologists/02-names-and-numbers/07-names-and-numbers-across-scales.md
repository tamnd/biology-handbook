---
title: Across scales
---

A program for a biologist may hold a bacterium in one box and a whale in the next. Not each box fits each scale.

## From a molecule to an ocean

| What you keep | A name with its unit | Type | Watch for |
| --- | --- | --- | --- |
| a stretch of [[dna>|DNA]] | `sequence` | `string` | `len` counts bytes, one for each of A, C, G and T |
| the mass of a bacterium | `cellPicograms` | `float64` | pg, and not the grams of the next line |
| the mass of a penguin | `massGrams` | `float64` | the bag |
| the mass of a blue whale | `massKilograms` | `float64` | kg here and g above |

Look at the second column. Three rows give a mass, each in its own unit. That is no fault, because a whale in grams is as awkward as a bacterium in kilograms. It becomes a fault in a line where two of them meet, and there the names warn you.

## The whale and the bacterium

The largest blue whales (*Balaenoptera musculus*) weigh about 270 t, by an estimate from their length [@motani2024]. That is 270 million grams. A bacterium weighs about \qty{1}{pg}. Let one bacterium land on the whale, and ask the machine for the new mass.

```go file=examples/F6/c02whale/main.go region=program
func main() {
    whaleGrams := 270e6
    bacteriumGrams := 1e-12
    togetherGrams := whaleGrams + bacteriumGrams
    fmt.Println(togetherGrams == whaleGrams)
    fmt.Println(togetherGrams - whaleGrams)
}
```

```text file=examples/F6/c02whale/session.txt region=run
$ go run .
true
0
```

The whale with the bacterium is equal to the whale. The bacterium is gone.

A `float64` keeps 15 or 16 digits, counted from the first one that is not zero. To write the whale and the bacterium together you would need 21 digits: 270,000,000.000000000001. The machine keeps the front of the number, and the bacterium sits at the far end. For the whale this does not matter, as no scale could find it either. It matters when a program adds a million small things to a large one and loses each of them.

## A fish that needs a larger box

Boxes of a fixed size are built into the files that biologists send to each other. The common format for reads of DNA keeps a place on a chromosome in 32 on-off switches, which gives room for places up to 2,147,483,647 [@samspec2025]. The whole human genome has about 3,055 million letters, spread over 23 chromosomes, so this looked like plenty.

Then came the South American lungfish (*Lepidosiren paradoxa*), an eel-shaped fish that breathes air. Its [[genome-size>|genome]] has about 91 thousand million letters. Of its 19 chromosomes, 18 are each longer than the whole human genome [@schartl2024]. A place near the end of such a chromosome does not fit into that box. Nobody made a mistake here. People chose a box with the living things in mind that they knew. For a program of today, ask for the largest value that could come, and leave room above it.
