---
title: A map from name to count
---

The morning at the window went on, and the list has eight birds now. How many of each kind? On paper you would draw two columns, write each new name once on the left, and put a stroke on the right each time the bird comes. Do it by hand first. The list, an example with made-up birds, is: tree sparrow, spotted dove, tree sparrow, great egret, tree sparrow, red-whiskered bulbul (*Pycnonotus jocosus*), spotted dove, tree sparrow. You should have four strokes for the sparrow, two for the dove, and one for each of the others. That is eight strokes for eight birds.

The program can hold this card.

::: definition def:f6-05-map (Map)
A **map of keys and values**, or map for short, is a card with two columns. You give it a key, such as a name, and it gives you the value that stands beside this key. Each key is there once.
:::

Here is the tally. The slice `birds` holds the eight names, and @fig:f6-05-tally shows how the card grows.

```go file=examples/F6/c05tally/main.go region=tally
counts := map[string]int{}
for _, name := range birds {
    counts[name]++
}
names := []string{}
for name := range counts {
    names = append(names, name)
}
slices.Sort(names)
for _, name := range names {
    fmt.Println(counts[name], name)
}
```

```text file=examples/F6/c05tally/session.txt region=run
$ go run .
1 great egret
1 red-whiskered bulbul
2 spotted dove
4 tree sparrow
```

The type `map[string]int` says: the keys are texts, and the values are whole numbers. The card starts empty, and the first loop makes the strokes. `counts[name]++` finds the row of this name and adds 1. When the name is not on the card yet, the map gives 0 for it, and the row appears with the value 1.

::: figure fig:f6-05-tally {fig=f6-05-tally width=1 alt="Eight birds in a row: sparrow, dove, sparrow, egret, sparrow, bulbul, dove, sparrow. Below them, three states of a card. After 1 bird: tree sparrow 1. After 4 birds: tree sparrow 2, spotted dove 1, great egret 1. After 8 birds: 4, 2, 1, and a new row, red-whiskered bulbul 1."}
The row of birds goes past once, and the card grows. A new name gets a new row, and an old name gets one more stroke.
:::

Why does the program not walk along the map and print each row? You can do that, with `for name, count := range counts`. But the order of the rows in a map is not fixed. The specification of Go says that it may differ from one walk to the next [@gospec2026]. So the program collects the names in a slice, sorts the slice with `slices.Sort`, and walks along that. The kit `slices` comes with Go. You name it in the `import` lines beside `fmt`.

## Not seen, or never looked for?

Now ask the card for a bird that is not on it. A field worker had a list of two birds to look for on a rice field: the tree sparrow and the cattle egret (*Bubulcus ibis*). They saw four sparrows and no cattle egret, and wrote a zero, as one should. Nobody asked them about the great egret.

```go file=examples/F6/c05missing/main.go region=missing
counts := map[string]int{"tree sparrow": 4, "cattle egret": 0}
n, ok := counts["cattle egret"]
fmt.Println("cattle egret", n, ok)
n, ok = counts["great egret"]
fmt.Println("great egret ", n, ok)
```

```text file=examples/F6/c05missing/session.txt region=run
$ go run .
cattle egret 0 true
great egret  0 false
```

Both counts print as 0. But the two zeros are different facts about the field. The first says: someone looked for the cattle egret and there was none. The second says: this card has no row for the great egret. It may have stood in the middle of the field.

That is what the second result is for: a `bool` that says whether the name has a row. By custom it is called `ok`. If you ask for one thing only, you get the 0 without any warning. In biology an absence is a finding, and it needs somebody who has looked. So ask with `ok` whenever a zero would mean something.

## One species, two keys

A map compares names letter by letter. For us, "Tree sparrow" and "tree sparrow" are one bird. For the map they are two rows, and a card with both says that there are two species. A name with a space at its end is a third. The repair adds the wrong row to the right one and takes the wrong row away with `delete`:

```go file=examples/F6/c05merge/main.go region=merge
counts["tree sparrow"] += counts["Tree sparrow"]
delete(counts, "Tree sparrow")
```

With four and two sparrows under the two names, `fmt.Println(counts)` printed `map[Tree sparrow:2 tree sparrow:4]` before the repair and `map[tree sparrow:6]` after it. The sum of all counts is a good check of each such repair: it must not change.

::: check chk:f6-05-two-zeros
A colleague writes: "The program printed 0 for the great egret, so there are no great egrets in our park." Which line of the program would you ask to see?
:::
