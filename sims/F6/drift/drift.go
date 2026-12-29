package main

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"strconv"
	"strings"
)

// A geneCopy is one agent: one copy of the gene.
type geneCopy struct {
	founder int  // the number of the copy at the start from which it comes
	variant bool // true for the variant, false for the old spelling
}

// firstGeneration makes the copies of the start. Each one is its own founder.
// The first ones are the variant.
func firstGeneration(copies, variants int) []geneCopy {
	first := make([]geneCopy, copies)
	for i := range first {
		first[i] = geneCopy{founder: i, variant: i < variants}
	}
	return first
}

// nextGeneration makes as many new copies as there are now. Each new copy takes
// one old copy at random, each with the same chance, and becomes like it. The
// rule does not look at the field variant: the variant is neutral.
func nextGeneration(dice *rand.Rand, now []geneCopy) []geneCopy {
	next := make([]geneCopy, len(now))
	for i := range next {
		next[i] = now[dice.IntN(len(now))]
	}
	return next
}

// countVariants counts the copies of the variant.
func countVariants(now []geneCopy) int {
	count := 0
	for _, c := range now {
		if c.variant {
			count++
		}
	}
	return count
}

// oneFounder says whether all copies come from the same copy of the start.
func oneFounder(now []geneCopy) bool {
	for _, c := range now {
		if c.founder != now[0].founder {
			return false
		}
	}
	return true
}

// runIsland gives all generations of one island, from the start to the first
// one in which all copies have the same founder.
func runIsland(dice *rand.Rand, copies, variants int) [][]geneCopy {
	now := firstGeneration(copies, variants)
	all := [][]geneCopy{now}
	for !oneFounder(now) {
		now = nextGeneration(dice, now)
		all = append(all, now)
	}
	return all
}

// letters writes one letter for each copy, in the order of the founders. The
// variant has capital letters.
func letters(now []geneCopy) string {
	const alphabet = "abcdefghijklmnopqrstuvwxyz"
	var signs []string
	for _, c := range slices.SortedFunc(slices.Values(now), func(a, b geneCopy) int { return a.founder - b.founder }) {
		sign := alphabet[c.founder : c.founder+1]
		if c.variant {
			sign = strings.ToUpper(sign)
		}
		signs = append(signs, sign)
	}
	return strings.Join(signs, " ")
}

// shown are the generations for which the program prints the mean share.
var shown = []int{0, 1, 2, 5, 10, 20, 50, 100, 200}

// ends is what a run of many islands gives.
type ends struct {
	wins        []int // for each founder, the islands on which all copies come from it
	fixed       int   // the islands on which all copies are the variant
	generations int   // all islands together, until one founder is left
	variants    []int // the copies of the variant in the generations 0, 1 and so on, all islands together
	lostBy      []int // the islands without the variant, for each generation
	fixedBy     []int // the islands with nothing but the variant, for each generation
}

// runIslands runs many islands and counts how they end.
func runIslands(dice *rand.Rand, copies, variants, islands int) ends {
	last := shown[len(shown)-1]
	e := ends{
		wins:     make([]int, copies),
		variants: make([]int, last+1),
		lostBy:   make([]int, last+1),
		fixedBy:  make([]int, last+1),
	}
	for range islands {
		island := runIsland(dice, copies, variants)
		final := len(island) - 1
		winner := island[final][0]
		e.wins[winner.founder]++
		if winner.variant {
			e.fixed++
		}
		e.generations += final
		for generation := range last + 1 {
			// After the last generation of the island nothing changes any more.
			count := countVariants(island[min(generation, final)])
			e.variants[generation] += count
			if count == 0 {
				e.lostBy[generation]++
			}
			if count == copies {
				e.fixedBy[generation]++
			}
		}
	}
	return e
}

// study does all the work of the program.
func study(copies, variants, islands int, seed uint64) result {
	var text strings.Builder
	fmt.Fprintf(&text, "seed %d, %d copies, %d of them the variant\n", seed, copies, variants)

	// Part 1: one island. Each part has random numbers of its own.
	island := runIsland(rand.New(rand.NewPCG(seed, 1)), copies, variants)
	islandRows := [][]string{{"generation", "copy", "founder", "variant"}}
	for generation, now := range island {
		for i, c := range now {
			islandRows = append(islandRows, []string{strconv.Itoa(generation), strconv.Itoa(i + 1),
				strconv.Itoa(c.founder + 1), strconv.FormatBool(c.variant)})
		}
	}
	if copies <= 26 { // there are only 26 letters
		text.WriteString("\none island: a letter for each founder, capital letters for the variant\n")
		for generation, now := range island {
			fmt.Fprintf(&text, "%4d  %s\n", generation, letters(now))
		}
	}

	// Part 2: many islands.
	e := runIslands(rand.New(rand.NewPCG(seed, 2)), copies, variants, islands)
	share := float64(variants) / float64(copies)
	fmt.Fprintf(&text, "\n%d islands\ngeneration  mean share    lost   fixed\n", islands)
	meanRows := [][]string{{"generation", "mean_share", "expected", "lost", "fixed"}}
	for generation, count := range e.variants {
		mean := float64(count) / float64(copies*islands)
		if slices.Contains(shown, generation) {
			fmt.Fprintf(&text, "%10d  %10.4f  %6d  %6d\n", generation, mean, e.lostBy[generation], e.fixedBy[generation])
		}
		meanRows = append(meanRows, []string{strconv.Itoa(generation), number(mean), number(share),
			strconv.Itoa(e.lostBy[generation]), strconv.Itoa(e.fixedBy[generation])})
	}
	fmt.Fprintf(&text, "\nthe variant is fixed on %d islands (expected %.1f, the share of the start)\n", e.fixed, share*float64(islands))
	fmt.Fprintf(&text, "mean time until one founder is left: %.1f generations\n", float64(e.generations)/float64(islands))
	each := float64(islands) / float64(copies)
	fmt.Fprintf(&text, "each founder is the last one on about as many islands (expected %.1f):\n", each)
	founderRows := [][]string{{"founder", "variant", "islands", "expected"}}
	for i, wins := range e.wins {
		fmt.Fprintf(&text, " %d", wins)
		if i%8 == 7 || i == copies-1 { // eight numbers on a line
			fmt.Fprintln(&text)
		}
		founderRows = append(founderRows, []string{strconv.Itoa(i + 1), strconv.FormatBool(i < variants), strconv.Itoa(wins), number(each)})
	}

	return result{
		text:   text.String(),
		tables: map[string][][]string{"island.csv": islandRows, "means.csv": meanRows, "founders.csv": founderRows},
		summary: map[string]any{
			"simulated": true, "seed": seed, "copies": copies, "variants": variants, "islands": islands,
			"fixed": e.fixed, "fixed_share": float64(e.fixed) / float64(islands), "expected_share": share,
			"mean_generations_to_one_founder":  float64(e.generations) / float64(islands),
			"first_island_generations":         len(island) - 1,
			"first_island_fixed":               island[len(island)-1][0].variant,
			"fewest_and_most_wins_of_founders": []int{slices.Min(e.wins), slices.Max(e.wins)},
		},
	}
}
