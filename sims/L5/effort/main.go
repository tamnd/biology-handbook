// Command effort shows how the number of kinds that you have found grows with
// the number of animals that you have seen. It is the simulation of L5,
// Chapter 12.
//
//	go run ./L5/effort -out L5/effort/out
//
// Two places have the same number of kinds, S. In the even place each kind is
// equally common. In the uneven place a few kinds are common and many are rare:
// the second kind is half as common as the first, the third one third as
// common, and so on. Each sighting is one animal, and its kind comes by chance.
//
// After n sightings a kind with the share p is still missing with the chance
// (1 - p)^n. So the mean number of kinds found is the sum of 1 - (1 - p)^n over
// all kinds. In the even place this is S(1 - (1 - 1/S)^n).
//
// The program writes curves.csv, hours.csv, needed.csv and summary.json. With
// no -out it prints a summary of one line.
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
	"sort"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "effort:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("effort", flag.ContinueOnError)
	fs.SetOutput(w)
	kinds := fs.Int("kinds", 50, "the number of kinds that live at the place")
	rate := fs.Int("rate", 20, "the number of sightings in one hour")
	hours := fs.Int("hours", 20, "the number of hours")
	walks := fs.Int("walks", 2000, "the number of simulated observers")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *kinds < 2 || *kinds > 1000:
		return errors.New("-kinds must be from 2 to 1000")
	case *rate < 1 || *rate > 1000 || *hours < 1 || *hours > 100:
		return errors.New("-rate must be from 1 to 1000 and -hours from 1 to 100")
	case *walks < 2 || *walks > 100000:
		return errors.New("-walks must be from 2 to 100000")
	}

	n := *rate * *hours
	places := []struct {
		name   string
		shares []float64
	}{{"even", even(*kinds)}, {"uneven", uneven(*kinds)}}
	found := make([][][]int, len(places)) // place, sightings, observer
	for i, p := range places {
		rng := rand.New(rand.NewPCG(*seed, uint64(i+1)))
		found[i] = make([][]int, n+1)
		for j := range found[i] {
			found[i][j] = make([]int, *walks)
		}
		for k := range *walks {
			for j, count := range walk(rng, p.shares, n) {
				found[i][j][k] = count
			}
		}
	}
	if *out == "" {
		fmt.Fprintf(w, "%d kinds, %d sightings: the even place shows %.1f kinds on average (exact %.1f), the uneven place %.1f (exact %.1f)\n",
			*kinds, n, average(found[0][n]), expected(places[0].shares, n), average(found[1][n]), expected(places[1].shares, n))
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./L5/effort -kinds %d -rate %d -hours %d -walks %d -seed %d -out L5/effort/out\n", *kinds, *rate, *hours, *walks, *seed)

	curves := [][]string{{"sightings", "hours"}}
	for _, p := range places {
		for _, column := range []string{"exact_mean", "simulated_mean", "low_10_percent", "high_10_percent", "one_observer"} {
			curves[0] = append(curves[0], p.name+"_"+column)
		}
	}
	for j := 0; j <= n; j += max(1, *rate/4) {
		row := []string{strconv.Itoa(j), num(float64(j) / float64(*rate))}
		for i, p := range places {
			all := append([]int(nil), found[i][j]...)
			sort.Ints(all)
			row = append(row, num(expected(p.shares, j)), num(average(all)),
				strconv.Itoa(all[len(all)/10]), strconv.Itoa(all[len(all)-1-len(all)/10]), strconv.Itoa(found[i][j][0]))
		}
		curves = append(curves, row)
	}

	byHour := [][]string{{"hour", "even_new_kinds", "uneven_new_kinds"}}
	for h := 1; h <= *hours; h++ {
		row := []string{strconv.Itoa(h)}
		for _, p := range places {
			row = append(row, num(expected(p.shares, h**rate)-expected(p.shares, (h-1)**rate)))
		}
		byHour = append(byHour, row)
	}

	needed := [][]string{{"share_of_the_kinds", "even_sightings", "uneven_sightings"}}
	for _, share := range []float64{0.5, 0.8, 0.9, 0.95} {
		row := []string{num(share)}
		for _, p := range places {
			row = append(row, strconv.Itoa(enough(p.shares, share)))
		}
		needed = append(needed, row)
	}

	for name, rows := range map[string][][]string{"curves.csv": curves, "hours.csv": byHour, "needed.csv": needed} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "kinds": *kinds, "sightings": n, "rate": *rate, "hours": *hours, "walks": *walks, "seed": *seed,
		"even_exact_mean": round(expected(places[0].shares, n)), "even_simulated_mean": round(average(found[0][n])),
		"uneven_exact_mean": round(expected(places[1].shares, n)), "uneven_simulated_mean": round(average(found[1][n])),
		"uneven_most_common_share": round(places[1].shares[0]), "uneven_rarest_share": round(places[1].shares[*kinds-1]),
	})
}

func even(kinds int) []float64 {
	shares := make([]float64, kinds)
	for i := range shares {
		shares[i] = 1 / float64(kinds)
	}
	return shares
}

// uneven gives the kinds shares in the ratio 1, 1/2, 1/3, 1/4 and so on.
func uneven(kinds int) []float64 {
	shares := make([]float64, kinds)
	sum := 0.0
	for i := range shares {
		shares[i] = 1 / float64(i+1)
		sum += shares[i]
	}
	for i := range shares {
		shares[i] /= sum
	}
	return shares
}

// walk sees n animals, one after the other. It gives the number of kinds found
// after 0, 1, 2 and up to n sightings.
func walk(rng *rand.Rand, shares []float64, n int) []int {
	upTo := make([]float64, len(shares)) // the shares of the kinds up to this one
	sum := 0.0
	for i, p := range shares {
		sum += p
		upTo[i] = sum
	}
	upTo[len(upTo)-1] = 1
	seen := make([]bool, len(shares))
	found := make([]int, n+1)
	for j := 1; j <= n; j++ {
		x := rng.Float64()
		kind := sort.Search(len(upTo), func(i int) bool { return x < upTo[i] })
		found[j] = found[j-1]
		if !seen[kind] {
			seen[kind] = true
			found[j]++
		}
	}
	return found
}

// expected is the exact mean number of kinds found after n sightings.
func expected(shares []float64, n int) float64 {
	sum := 0.0
	for _, p := range shares {
		sum += 1 - math.Pow(1-p, float64(n))
	}
	return sum
}

// spread is the exact standard deviation of the number of kinds found. Two
// kinds with the shares p and q are both missing with the chance (1 - p - q)^n.
func spread(shares []float64, n int) float64 {
	v := 0.0
	for i, p := range shares {
		a := math.Pow(1-p, float64(n))
		v += a * (1 - a)
		for _, q := range shares[:i] {
			v += 2 * (math.Pow(max(0, 1-p-q), float64(n)) - a*math.Pow(1-q, float64(n)))
		}
	}
	return math.Sqrt(max(0, v))
}

// enough is the smallest number of sightings with a mean of at least this share
// of the kinds.
func enough(shares []float64, share float64) int {
	return sort.Search(1<<30, func(n int) bool { return expected(shares, n) >= share*float64(len(shares)) })
}

func average(xs []int) float64 {
	sum := 0
	for _, x := range xs {
		sum += x
	}
	return float64(sum) / float64(len(xs))
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
