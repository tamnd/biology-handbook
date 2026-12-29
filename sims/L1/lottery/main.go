// Command lottery follows a forest in which trees die and are replaced by lot,
// with no differences between the species. It is the simulation of L1, Chapter 13.
//
//	go run ./L1/lottery -out L1/lottery/out
//
// The forest has room for J trees and starts with the same number of trees of
// each species. At each step one tree dies, and each tree has the same chance to
// be the one. A seedling takes its place at once. Its parent is one of the other
// J - 1 trees, each with the same chance. With the chance m the seed comes from
// outside instead, where all the species of the start are equally common.
//
// No species is better than another. So the share of a species has no direction,
// and its mean over many forests stays the same. In each one forest the shares
// wander, and with no seeds from outside the species are lost one after another.
// The chance that two trees picked at random belong to different species falls
// by the factor 1 - 2/(J (J - 1)) at each death.
//
// The numbers are made up: one tree in 100 dies each year. One seed gives one
// result.
//
// It writes forest.csv (the trees of each species in one forest), forests.csv
// (the means over all forests, beside the exact values), ranks.csv (the trees of
// the most common species, the second and so on) and summary.json. With no -out
// it prints one line.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "lottery:", err)
		os.Exit(1)
	}
}

const (
	points = 100 // the times at which the program looks at the forests, after the start
	life   = 100 // the years in which as many trees die as the forest has
)

// lottery holds the number of trees, the number of species at the start and the
// chance that a seed comes from outside.
type lottery struct {
	trees, species int
	outside        float64
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("lottery", flag.ContinueOnError)
	fs.SetOutput(w)
	trees := fs.Int("trees", 500, "the trees of the forest")
	species := fs.Int("species", 10, "the species at the start, all with the same number of trees")
	outside := fs.Float64("outside", 0, "the chance that a seed comes from outside the forest")
	years := fs.Int("years", 10000, "the time to follow; one tree in 100 dies each year")
	forests := fs.Int("forests", 4000, "the number of forests")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *trees < 2 || *trees > 100000 || *species < 2 || *species > 1000 || *trees%*species != 0 {
		return errors.New("-trees must be from 2 to 100,000, -species from 2 to 1000, and the trees must divide by the species")
	}
	if !(*outside >= 0 && *outside <= 1) {
		return errors.New("-outside must be from 0 to 1")
	}
	if *years < 1 || *years > 10000000 || *forests < 2 || *forests > 1000000 {
		return errors.New("-years must be from 1 to 10,000,000 and -forests from 2 to 1,000,000")
	}
	deaths := *trees * *years / life
	if deaths < points || float64(deaths)*float64(*forests) > 5e9 || float64(deaths)*float64(*trees) > 5e9 {
		return fmt.Errorf("this gives %d deaths in each forest: take at least %d, and not more than 5 billion in all", deaths, points)
	}
	l := lottery{*trees, *species, *outside}

	// The program looks at each forest after at[i] deaths.
	at := make([]int, points+1)
	for i := range at {
		at[i] = deaths * i / points
	}
	rng := rand.New(rand.NewPCG(*seed, 1))
	var one [][]int
	squares := 0.0 // the sum of the squares of the trees of species 1 at the end
	first, differ, left := make([]float64, points+1), make([]float64, points+1), make([]float64, points+1)
	ranks := make([]float64, *species)
	single, share := 0, 1/float64(*forests)
	for f := range *forests {
		counts := l.follow(rng, at)
		if f == 0 {
			one = counts
		}
		for i, c := range counts {
			first[i] += float64(c[0]) * share
			differ[i] += unlike(c) * share
			left[i] += float64(present(c)) * share
		}
		last := slices.Clone(counts[points])
		squares += float64(last[0]) * float64(last[0]) * share
		slices.SortFunc(last, func(a, b int) int { return b - a })
		for i, n := range last {
			ranks[i] += float64(n) * share
		}
		if last[0] == *trees {
			single++
		}
	}
	se := math.Sqrt((squares - first[points]*first[points]) / float64(*forests-1)) // the standard error of the mean
	exactDiffer, exactLeft := l.unlikeAfter(at), l.presentAfter(at)
	if *out == "" {
		fmt.Fprintf(w, "%d forests after %d years: mean of species 1 %.4g trees (standard error %.2g, exact %.4g); two trees differ with the chance %.4f (exact %.4f, at the start %.4f); species left %.3f (exact %.3f)\n", *forests, *years, first[points], se, float64(*trees)/float64(*species), differ[points], exactDiffer[points], exactDiffer[0], left[points], exactLeft[points])
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./L1/lottery -trees %d -species %d -outside %g -years %d -forests %d -seed %d -out L1/lottery/out\n", *trees, *species, *outside, *years, *forests, *seed)
	forest, means := [][]string{{"years"}}, [][]string{{"years", "deaths", "mean_trees_of_species_1", "exact_mean_trees", "two_trees_differ", "exact_two_trees_differ", "species_left", "exact_species_left"}}
	for s := range *species {
		forest[0] = append(forest[0], fmt.Sprintf("species_%d", s+1))
	}
	for i, d := range at {
		year := num(float64(d) * life / float64(*trees))
		row := []string{year}
		for _, n := range one[i] {
			row = append(row, strconv.Itoa(n))
		}
		forest = append(forest, row)
		means = append(means, []string{year, strconv.Itoa(d), num(first[i]), num(float64(*trees) / float64(*species)), num(differ[i]), num(exactDiffer[i]), num(left[i]), num(exactLeft[i])})
	}
	order := [][]string{{"rank", "mean_trees_at_the_end", "trees_at_the_end_of_the_first_forest"}}
	last := slices.Clone(one[points])
	slices.SortFunc(last, func(a, b int) int { return b - a })
	for i := range ranks {
		order = append(order, []string{strconv.Itoa(i + 1), num(ranks[i]), strconv.Itoa(last[i])})
	}
	for name, rows := range map[string][][]string{"forest.csv": forest, "forests.csv": means, "ranks.csv": order} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "trees": *trees, "species": *species, "outside": *outside, "years": *years, "deaths": deaths, "forests": *forests,
		"mean_trees_of_species_1": round(first[points]), "standard_error": round(se), "exact_mean_trees": round(float64(*trees) / float64(*species)),
		"two_trees_differ_at_the_start": round(exactDiffer[0]), "two_trees_differ": round(differ[points]), "exact_two_trees_differ": round(exactDiffer[points]),
		"species_left": round(left[points]), "exact_species_left": round(exactLeft[points]), "forests_with_one_species": single,
		"first_forest_at_the_end": one[points], "mean_trees_of_the_most_common": round(ranks[0]), "years_to_half_with_no_seeds_from_outside": round(-math.Ln2 / math.Log1p(-2/(float64(*trees)*float64(*trees-1))) * life / float64(*trees)),
	})
}

// follow plays the lottery in one forest and counts the trees of each species
// after each number of deaths in at.
func (l lottery) follow(rng *rand.Rand, at []int) [][]int {
	forest, counts := make([]int, l.trees), make([]int, l.species)
	for i := range forest {
		forest[i] = i % l.species
		counts[i%l.species]++
	}
	list, done := make([][]int, 0, len(at)), 0
	for _, stop := range at {
		for ; done < stop; done++ {
			dead, kind := rng.IntN(l.trees), 0
			if l.outside > 0 && rng.Float64() < l.outside {
				kind = rng.IntN(l.species)
			} else {
				parent := rng.IntN(l.trees - 1)
				if parent >= dead {
					parent++ // any tree but the dead one
				}
				kind = forest[parent]
			}
			counts[forest[dead]]--
			counts[kind]++
			forest[dead] = kind
		}
		list = append(list, slices.Clone(counts))
	}
	return list
}

// unlike is the chance that two different trees, picked at random, belong to
// different species.
func unlike(counts []int) float64 {
	trees, same := 0, 0
	for _, n := range counts {
		trees += n
		same += n * (n - 1)
	}
	return 1 - float64(same)/(float64(trees)*float64(trees-1))
}

func present(counts []int) int {
	kinds := 0
	for _, n := range counts {
		if n > 0 {
			kinds++
		}
	}
	return kinds
}

// next gives the mean of unlike after one more death. The pair holds the new
// tree with the chance 2/J. If the seed is from the forest, its parent is the
// other tree of the pair with the chance 1/(J - 1), and the two are then alike.
// If it is from outside, the two differ with the chance 1 - 1/S.
func (l lottery) next(h float64) float64 {
	j, s := float64(l.trees), float64(l.species)
	return h*(1-2/j) + 2/j*((1-l.outside)*(1-1/(j-1))*h+l.outside*(1-1/s))
}

// unlikeAfter is the exact mean of unlike after each number of deaths in at.
func (l lottery) unlikeAfter(at []int) []float64 {
	j := float64(l.trees)
	h, done, list := 1-(j/float64(l.species)-1)/(j-1), 0, []float64(nil)
	for _, stop := range at {
		for ; done < stop; done++ {
			h = l.next(h)
		}
		list = append(list, h)
	}
	return list
}

// steps gives the chances that a species with n trees gains and loses a tree at
// one death.
func (l lottery) steps(n int) (up, down float64) {
	j, x := float64(l.trees), float64(n)
	in := 1 / float64(l.species)
	up = (j - x) / j * ((1-l.outside)*x/(j-1) + l.outside*in)
	down = x / j * ((1-l.outside)*(j-x)/(j-1) + l.outside*(1-in))
	return up, down
}

// presentAfter is the exact mean number of species after each number of deaths
// in at. It follows the chance of each number of trees of one species.
func (l lottery) presentAfter(at []int) []float64 {
	now, next := make([]float64, l.trees+1), make([]float64, l.trees+1)
	up, down := make([]float64, l.trees+1), make([]float64, l.trees+1)
	for n := range now {
		up[n], down[n] = l.steps(n)
	}
	now[l.trees/l.species] = 1
	done, list := 0, []float64(nil)
	for _, stop := range at {
		for ; done < stop; done++ {
			for n := range now {
				next[n] = now[n] * (1 - up[n] - down[n])
				if n > 0 {
					next[n] += now[n-1] * up[n-1]
				}
				if n < l.trees {
					next[n] += now[n+1] * down[n+1]
				}
			}
			now, next = next, now
		}
		list = append(list, float64(l.species)*(1-now[0]))
	}
	return list
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

func writeJSON(path string, v any) error {
	data, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(data, '\n'), 0o644)
}

func writeCSV(path, comment string, rows [][]string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	if _, err := f.WriteString(comment); err != nil {
		return err
	}
	if err := csv.NewWriter(f).WriteAll(rows); err != nil {
		return err
	}
	return f.Close()
}
