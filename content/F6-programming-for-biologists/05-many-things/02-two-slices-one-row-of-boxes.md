---
title: Two slices, one row of boxes
---

A field book has four penguin masses in it, and one is wrong. Somebody typed 32500 for 3250, one zero too many. A penguin of \qty{32.5}{kg} would be a surprise: the gentoos, the heaviest species in this table, weigh about \qty{5}{kg}.

You know the rule from Volume F4: the raw record stays as it is, and you repair a copy. So you write what looks like a copy.

```go file=examples/F6/c05shared/main.go region=shared
raw := []float64{3750, 3800, 32500, 3450}
clean := raw
clean[2] = 3250
fmt.Println("raw:  ", raw)
fmt.Println("clean:", clean)
```

Stop here and predict both lines of the output.

```text file=examples/F6/c05shared/session.txt region=run
$ go run .
raw:   [3750 3800 3250 3450]
clean: [3750 3800 3250 3450]
```

The wrong value has gone from both. Your record no longer shows that there was ever a mistake, and the program ran without a message.

What happened? The line `clean := raw` copied the small box, which holds the place of the row. Now there are two small boxes, and both point to the same row, as @fig:f6-05-one-row shows. The Go specification says the same: slices can share the array that lies below them [@gospec2026].

::: figure fig:f6-05-one-row {fig=f6-05-one-row width=1 alt="(a) The small box raw points to a row of four boxes, 3750, 3800, 32500, 3450. (b) The small boxes raw and clean point to the same row. (c) The third box now holds 3250, and both names still point to the row. (d) Two rows: raw points to the old one with 32500, clean to a new one with 3250."}
(a) The record. (b) A second name for the same row. (c) The repair changes the only row there is. (d) With `make` and `copy` there are two rows, and the record keeps its mistake.
:::

## A real copy

A real copy needs new boxes. The tool `make` gives a new row of a length that you choose, filled with zeros. The tool `copy` then fills it, value by value: into `clean`, out of `raw`.

```go file=examples/F6/c05copied/main.go region=copied
clean := make([]float64, len(raw))
copy(clean, raw)
clean[2] = 3250
```

```text file=examples/F6/c05copied/session.txt region=run
$ go run .
raw:   [3750 3800 32500 3450]
clean: [3750 3800 3250 3450]
```

Now the record keeps what was typed, and the clean row has the right mass of the bird.

## A part of a row

You can ask for a part of a slice. Here are the sparrows counted at one window on the seven days of a week, an example with made-up numbers. On Saturday the count is 0, because the counter slept late. The real number, from a neighbour, was 8.

```go file=examples/F6/c05part/main.go region=part
week := []int{4, 7, 5, 9, 12, 0, 3}
weekend := week[5:7]
weekend[0] = 8
fmt.Println(week, len(weekend))
```

```text file=examples/F6/c05part/session.txt region=run
$ go run .
[4 7 5 9 12 8 3] 2
```

`week[5:7]` means: from the box with the number 5 up to the box with the number 7, and without the last one. So it has two boxes, 5 and 6. Again no value was copied. The slice `weekend` is a second small box that points into the middle of the same row [@gerrandslices2011]. Its box 0 is the box 5 of `week`. That is why the 0 in `week` became an 8. Here it is what we wanted.

So the sharing is not a fault of the language. It is quick, because nothing has to be copied. It is a trap only for a reader who does not know it. Keep three rules:

- `a := b` for two slices gives two names for one row.
- A function that gets a slice can change the boxes of the caller. Say so in its comment, or work on a copy.
- After `append`, put the result back under the same name: `birds = append(birds, name)`. If the row has a free box behind it, `append` uses that box. If it has none, `append` moves to a new, longer row.

::: check chk:f6-05-shared-or-not
`first := []int{3, 1, 4}`, then `second := first`, then `second[0] = 7`. What do `first[0]` and `second[0]` hold? Now replace the second line by a `make` and a `copy`, and answer again.
:::

::: check chk:f6-05-part-by-numbers
A slice `days` holds the counts of 30 days, with day 1 in the box 0. Write the part with the days 1 to 7, and the part with the days 8 to 14. How many boxes does each have?
:::
