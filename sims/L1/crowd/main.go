// Command crowd follows a population of snails in many ponds that are all alike.
// Births go on, and deaths grow with crowding. It is the simulation of L1,
// Chapter 7.
//
//	go run ./L1/crowd -out L1/crowd/out
//
// Each snail gives a young one at the constant rate b. Each snail dies at the
// rate d + r N/K, where N is the number in the pond and r = b - d. So the pond
// gains b N - (d + r N/K) N = r N (1 - N/K) snails each year on average, which
// is the logistic equation. This equation has a closed solution, and its rate is
// largest at N = K/2, where it is r K/4.
//
// The program does not use the equation to move the snails. It plays each birth
// and each death as one event, at a time that chance decides, with the method of
// Gillespie in lib/ssa. The ponds have the same rates and the same start, and
// their numbers still differ. Some ponds can lose all their snails.
//
// The program also works as a field worker does: it sorts all the pond years by
// the number of snails, and measures the births, the deaths and the growth at
// each number.
//
// The numbers are made up and belong to no species. Times are in years. One seed
// gives one result.
//
// It writes curve.csv (the closed solution beside the mean of the ponds),
// ponds.csv (20 ponds in time), growth.csv (the growth at each number),
// ends.csv (how many ponds have n snails at the end) and summary.json. With no
// -out it prints two lines.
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
	"strconv"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
	"github.com/tamnd/biology-handbook/sims/lib/ssa"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "crowd:", err)
		os.Exit(1)
	}
}

const (
	points    = 100 // the times at which the program looks at the ponds, after the start
	pathPonds = 20  // the ponds in ponds.csv
	classes   = 10  // the classes of growth.csv from 0 to K
)

// pond holds the rates of birth and of death with no crowding, for each year,
// the limit and the number at the start.
type pond struct {
	birth, death float64
	k, start     int
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("crowd", flag.ContinueOnError)
	fs.SetOutput(w)
	birth := fs.Float64("birth", 1.5, "the young that each snail gives in a year")
	death := fs.Float64("death", 0.5, "the rate of death of each snail in a pond with no crowding, for each year")
	k := fs.Int("k", 100, "the limit, the carrying capacity of a pond")
	start := fs.Int("start", 5, "the snails in each pond at the start")
	ponds := fs.Int("ponds", 1000, "the number of ponds")
	years := fs.Float64("years", 20, "the time to follow")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints two lines")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*death >= 0 && *birth > *death && *birth <= 20) {
		return errors.New("-death must be at least 0, and -birth must be above it and at most 20")
	}
	if *k < 2 || *k > 500 || *start < 1 || *start > 1000 {
		return errors.New("-k must be from 2 to 500 and -start from 1 to 1000")
	}
	if *ponds < pathPonds || *ponds > 100000 || !(*years > 0 && *years <= 1000) {
		return fmt.Errorf("-ponds must be from %d to 100,000 and -years above 0 and at most 1000", pathPonds)
	}
	p := pond{*birth, *death, *k, *start}
	if events := 2 * *birth * float64(max(*k, *start)) * *years * float64(*ponds); events > 1e9 {
		return errors.New("this needs more than a billion events: take fewer ponds or a shorter time")
	}

	times := make([]float64, points+1)
	for i := range times {
		times[i] = *years * float64(i) / points
	}
	numbers, seen := p.watch(rand.New(rand.NewPCG(*seed, 1)), *ponds, times)
	mean, variance := moments(numbers[points])
	empty := 0
	for _, n := range numbers[points] {
		if n == 0 {
			empty++
		}
	}
	chances := p.chances(*years)
	exactMean, exactVariance := spread(chances)
	best := seen[0]
	for _, c := range seen {
		if c.years > float64(*ponds)*0.01 && c.growth() > best.growth() {
			best = c
		}
	}
	if *out == "" {
		fmt.Fprintf(w, "%d ponds after %g years: mean %.4g snails (exact %.4g), standard deviation %.3g (exact %.3g), %d ponds empty (exact %.3g); closed solution %.4g\n", *ponds, *years, mean, exactMean, math.Sqrt(variance), math.Sqrt(exactVariance), empty, float64(*ponds)*chances[0], p.at(*years))
		fmt.Fprintf(w, "fastest growth: %.4g snails a year at %.4g snails in the ponds; %.4g a year at %.4g snails in the equation\n", best.growth(), best.number(), p.rate(float64(p.k)/2), float64(p.k)/2)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./L1/crowd -birth %g -death %g -k %d -start %d -ponds %d -years %g -seed %d -out L1/crowd/out\n", *birth, *death, *k, *start, *ponds, *years, *seed)
	curve := [][]string{{"years", "closed_solution", "rate", "mean_of_ponds", "standard_deviation_of_ponds", "number_with_no_limit"}}
	paths := [][]string{{"years"}}
	for c := range pathPonds {
		paths[0] = append(paths[0], fmt.Sprintf("pond_%d", c+1))
	}
	for i, t := range times {
		m, v := moments(numbers[i])
		curve = append(curve, []string{num(t), num(p.at(t)), num(p.rate(p.at(t))), num(m), num(math.Sqrt(v)), num(float64(p.start) * math.Exp(p.r()*t))})
		row := []string{num(t)}
		for c := range pathPonds {
			row = append(row, strconv.Itoa(numbers[i][c]))
		}
		paths = append(paths, row)
	}
	growth := [][]string{{"mean_snails", "pond_years", "births", "deaths", "growth_per_pond_and_year", "growth_of_the_equation", "growth_per_snail_and_year", "births_per_snail_and_year", "deaths_per_snail_and_year"}}
	for _, c := range seen {
		if c.years > 0 {
			n := c.number()
			growth = append(growth, []string{num(n), num(c.years), strconv.Itoa(c.births), strconv.Itoa(c.deaths), num(c.growth()), num(p.rate(n)), num(c.growth() / n), num(float64(c.births) / c.snailYears), num(float64(c.deaths) / c.snailYears)})
		}
	}
	largest, tally := 0, map[int]int{}
	for _, n := range numbers[points] {
		tally[n]++
		largest = max(largest, n)
	}
	ends := [][]string{{"snails", "ponds", "ponds_expected"}}
	for n := range largest + 1 {
		expected := 0.0
		if n < len(chances) {
			expected = chances[n] * float64(*ponds)
		}
		ends = append(ends, []string{strconv.Itoa(n), strconv.Itoa(tally[n]), num(expected)})
	}
	for name, rows := range map[string][][]string{"curve.csv": curve, "ponds.csv": paths, "growth.csv": growth, "ends.csv": ends} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	summary := map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "birth": p.birth, "death": p.death, "r": round(p.r()), "k": p.k, "start": p.start, "ponds": *ponds, "years": *years,
		"largest_rate_of_the_equation": round(p.rate(float64(p.k) / 2)), "closed_solution_at_the_end": round(p.at(*years)),
		"fastest_growth_in_the_ponds": round(best.growth()), "snails_at_the_fastest_growth": round(best.number()),
		"mean_at_the_end": round(mean), "exact_mean_at_the_end": round(exactMean), "standard_deviation_at_the_end": round(math.Sqrt(variance)), "exact_standard_deviation_at_the_end": round(math.Sqrt(exactVariance)),
		"empty_ponds": empty, "empty_ponds_expected": round(chances[0] * float64(*ponds)), "most_snails_at_the_end": largest,
	}
	if 2*p.start < p.k {
		summary["years_to_half_of_the_limit"] = round(p.half())
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// r is the growth for each snail in a pond with no crowding.
func (p pond) r() float64 { return p.birth - p.death }

// births and deaths are the rates of the whole pond with n snails.
func (p pond) births(n float64) float64 { return p.birth * n }
func (p pond) deaths(n float64) float64 { return (p.death + p.r()*n/float64(p.k)) * n }

// rate is the logistic equation, r n (1 - n/K).
func (p pond) rate(n float64) float64 { return p.r() * n * (1 - n/float64(p.k)) }

// at is the closed solution of the logistic equation.
func (p pond) at(t float64) float64 {
	k, start := float64(p.k), float64(p.start)
	return k / (1 + (k-start)/start*math.Exp(-p.r()*t))
}

// half is the time at which the closed solution passes K/2.
func (p pond) half() float64 {
	return math.Log(float64(p.k-p.start)/float64(p.start)) / p.r()
}

// class adds up all that happened while a pond held about the same number of
// snails.
type class struct {
	years, snailYears float64
	births, deaths    int
}

// number is the mean number of snails of the class. A class that no pond was in
// has the number 0 and the growth 0.
func (c class) number() float64 {
	if c.years == 0 {
		return 0
	}
	return c.snailYears / c.years
}

// growth is what one pond of the class gains in a year.
func (c class) growth() float64 {
	if c.years == 0 {
		return 0
	}
	return float64(c.births-c.deaths) / c.years
}

// watch follows all ponds. It gives the numbers of all ponds at each of the
// times, and the classes of growth. The middle of class i is i K/10.
func (p pond) watch(rng *rand.Rand, ponds int, times []float64) ([][]int, []class) {
	numbers := make([][]int, len(times))
	for i := range numbers {
		numbers[i] = make([]int, ponds)
	}
	reactions := []ssa.Reaction{
		{Rate: func(n []int) float64 { return p.births(float64(n[0])) }, Change: []int{1}},
		{Rate: func(n []int) float64 { return p.deaths(float64(n[0])) }, Change: []int{-1}},
	}
	var seen []class
	end := times[len(times)-1]
	for c := range ponds {
		last, before, next := 0.0, p.start, 0
		// stay books the time from the last event to t, with the old number.
		stay := func(t float64) *class {
			for next < len(times) && times[next] < t {
				numbers[next][c] = before
				next++
			}
			i := int(math.Round(float64(before*classes) / float64(p.k)))
			for len(seen) <= i {
				seen = append(seen, class{})
			}
			if before > 0 {
				seen[i].years += t - last
				seen[i].snailYears += (t - last) * float64(before)
			}
			return &seen[i]
		}
		ssa.Run(rng, []int{p.start}, reactions, end, func(t float64, n []int) {
			was := stay(t)
			if n[0] > before {
				was.births++
			} else if n[0] < before {
				was.deaths++
			}
			last, before = t, n[0]
		})
		stay(end)
		for ; next < len(times); next++ {
			numbers[next][c] = before
		}
	}
	return numbers, seen
}

// chances gives the exact chance of each number of snails after the given time.
// It solves the master equation: the chance of n grows by births from n - 1 and
// by deaths from n + 1, and falls by the births and deaths at n.
func (p pond) chances(years float64) []float64 {
	top := float64(max(p.k, p.start))
	size := int(top+12*math.Sqrt(top*p.birth/p.r())) + 20
	y := make([]float64, size)
	y[p.start] = 1
	change := func(_ float64, y []float64) []float64 {
		z := make([]float64, size)
		for n := 1; n < size; n++ {
			up, down := p.births(float64(n))*y[n], p.deaths(float64(n))*y[n]
			if n == size-1 {
				up = 0
			} else {
				z[n+1] += up
			}
			z[n] -= up + down
			z[n-1] += down
		}
		return z
	}
	fastest := p.births(float64(size)) + p.deaths(float64(size))
	steps := int(math.Ceil(years * fastest))
	h := years / float64(steps)
	for i := range steps {
		y = ode.Step(change, float64(i)*h, y, h)
	}
	return y
}

// spread gives the mean and the variance of a list of chances.
func spread(chances []float64) (mean, variance float64) {
	for n, c := range chances {
		mean += float64(n) * c
	}
	for n, c := range chances {
		variance += (float64(n) - mean) * (float64(n) - mean) * c
	}
	return mean, variance
}

// moments gives the mean, and the variance with the divisor n - 1.
func moments(numbers []int) (mean, variance float64) {
	for _, n := range numbers {
		mean += float64(n)
	}
	mean /= float64(len(numbers))
	for _, n := range numbers {
		variance += (float64(n) - mean) * (float64(n) - mean)
	}
	return mean, variance / float64(len(numbers)-1)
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
