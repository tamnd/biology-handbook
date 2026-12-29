package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"slices"
	"strconv"
	"strings"
)

// resample draws as many values as the sample has. Each draw takes one of all
// the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, sample []float64) []float64 {
	again := make([]float64, len(sample))
	for i := range again {
		again[i] = sample[dice.IntN(len(sample))]
	}
	return again
}

// mean needs at least one value.
func mean(values []float64) float64 {
	sum := 0.0
	for _, value := range values {
		sum += value
	}
	return sum / float64(len(values))
}

// variance is the mean of the squared distances from the mean. The divisor is n
// and not n - 1.
func variance(values []float64) float64 {
	centre, sum := mean(values), 0.0
	for _, value := range values {
		sum += (value - centre) * (value - centre)
	}
	return sum / float64(len(values))
}

// median is the value in the middle, or the mean of the two in the middle.
func median(values []float64) float64 {
	sorted := slices.Sorted(slices.Values(values)) // a sorted copy
	middle := len(sorted) / 2
	if len(sorted)%2 == 1 {
		return sorted[middle]
	}
	return (sorted[middle-1] + sorted[middle]) / 2
}

// largest is the largest value.
func largest(values []float64) float64 { return slices.Max(values) }

// workers gives the function for each word that -what permits.
var workers = map[string]func([]float64) float64{"mean": mean, "median": median, "largest": largest}

// bootstrap works out one number for each of many resamples.
func bootstrap(dice *rand.Rand, sample []float64, work func([]float64) float64, rounds int) []float64 {
	results := make([]float64, rounds)
	for i := range results {
		results[i] = work(resample(dice, sample))
	}
	return results
}

// middle95 leaves out the smallest 2.5 percent and the largest 2.5 percent and
// gives the ends of the rest.
func middle95(results []float64) (low, high float64) {
	sorted := slices.Sorted(slices.Values(results))
	left := len(sorted) / 40 // 2.5 percent is one in 40
	return sorted[left], sorted[len(sorted)-1-left]
}

// chanceOfLargest is the exact chance that a resample holds the largest value of
// the sample. It fails only when all n draws miss each copy of this value.
func chanceOfLargest(sample []float64) float64 {
	copies, top := 0, largest(sample)
	for _, value := range sample {
		if value == top {
			copies++
		}
	}
	n := float64(len(sample))
	return 1 - math.Pow(1-float64(copies)/n, n)
}

// study does all the work of the program.
func study(sample []float64, what string, rounds int, seed uint64) (result, error) {
	work, ok := workers[what]
	if !ok {
		return result{}, fmt.Errorf("-what must be mean, median or largest, and not %q", what)
	}
	dice := rand.New(rand.NewPCG(seed, 1))
	results := bootstrap(dice, sample, work, rounds)
	low, high := middle95(results)
	n := float64(len(sample))
	exact := variance(sample) / n // for the mean
	summary := map[string]any{
		"simulated": true, "seed": seed, "rounds": rounds, "what": what, "values": len(sample),
		"of_the_sample": work(sample), "sample_variance_divisor_n": variance(sample),
		"mean_of_resamples": mean(results), "variance_of_resamples": variance(results), "low_95": low, "high_95": high,
	}

	var text strings.Builder
	fmt.Fprintf(&text, "seed %d, %d resamples\n\n", seed, rounds)
	fmt.Fprintf(&text, "the sample: %d values, mean %.1f, variance %.1f (divisor %d)\n", len(sample), mean(sample), variance(sample), len(sample))
	if what != "mean" {
		fmt.Fprintf(&text, "%s of the sample: %.1f\n", what, work(sample))
	}
	fmt.Fprintf(&text, "\nthe %s of each resample\n", what)
	fmt.Fprintf(&text, "  mean of them all      %10.1f\n", mean(results))
	fmt.Fprintf(&text, "  variance              %10.1f\n", variance(results))
	fmt.Fprintf(&text, "  standard deviation    %10.1f\n", math.Sqrt(variance(results)))
	fmt.Fprintf(&text, "  95 of 100 lie from %.1f to %.1f\n", low, high)
	switch what {
	case "mean":
		fmt.Fprintf(&text, "\nexact, without dice: variance / n = %.1f / %d\n", variance(sample), len(sample))
		fmt.Fprintf(&text, "  variance              %10.1f\n", exact)
		fmt.Fprintf(&text, "  standard deviation    %10.1f\n", math.Sqrt(exact))
		summary["expected_variance"] = exact
	case "largest":
		same := 0
		for _, value := range results {
			if value == largest(sample) {
				same++
			}
		}
		percent := 100 * float64(same) / float64(rounds)
		fmt.Fprintf(&text, "\nresamples with the largest value of the sample: %.1f in 100 (exact %.1f)\n", percent, 100*chanceOfLargest(sample))
		fmt.Fprintln(&text, "resamples with a larger value: 0, because a resample has no new values")
		summary["percent_with_the_largest"] = percent
		summary["expected_percent_with_the_largest"] = 100 * chanceOfLargest(sample)
	}
	text.WriteString("\nhow often, one # for 1 percent\n")
	bars := writeBars(&text, results)

	rows := [][]string{{"round", what}}
	for i, value := range results {
		rows = append(rows, []string{strconv.Itoa(i + 1), number(value)})
	}
	return result{
		text:    text.String(),
		tables:  map[string][][]string{"resamples.csv": rows, "bars.csv": bars},
		summary: summary,
	}, nil
}

// writeBars puts the results into 12 groups of equal width and draws a bar for
// each group. It gives the groups back as a table.
func writeBars(text *strings.Builder, results []float64) [][]string {
	const groups = 12
	low, high := slices.Min(results), slices.Max(results)
	width := (high - low) / groups
	var count [groups]int
	for _, value := range results {
		group := 0
		if width > 0 {
			// The largest result lies on the edge of the last group.
			group = min(int((value-low)/width), groups-1)
		}
		count[group]++
	}
	rows := [][]string{{"from", "to", "resamples"}}
	for i, n := range count {
		from, to := low+float64(i)*width, low+float64(i+1)*width
		percent := int(math.Round(100 * float64(n) / float64(len(results))))
		line := fmt.Sprintf("%8.1f to %8.1f %6d %s", from, to, n, strings.Repeat("#", percent))
		fmt.Fprintln(text, strings.TrimRight(line, " "))
		rows = append(rows, []string{number(from), number(to), strconv.Itoa(n)})
	}
	return rows
}
