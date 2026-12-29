// Command priority lets several workers search for the same answer. It is the
// simulation of F9, Chapter 14.
//
//	go run ./F9/priority -out F9/priority/out
//
// All workers are equally good, and they start on the same day. Each one needs
// a random time. Who is first, and how long after that would the next one have
// had the answer? The program plays this story many times.
//
// The program writes first.csv, gaps.csv, result.txt and summary.json. With no
// -out it prints the result as text.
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
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "priority:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("priority", flag.ContinueOnError)
	fs.SetOutput(w)
	workers := fs.Int("workers", 5, "the number of workers on the question")
	years := fs.Float64("years", 10, "the mean time that one worker needs, in years")
	law := fs.String("law", "chance", "the law of the times: chance (the same chance in each year) or even (each time from 0 to twice the mean)")
	fast := fs.Float64("fast", 1, "worker 1 is so many times faster than each of the others")
	runs := fs.Int("runs", 10000, "how many times the search is played")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *workers < 2 || *workers > 1000:
		return errors.New("-workers must be from 2 to 1000")
	case !(*years >= 0.01 && *years <= 1000):
		return errors.New("-years must be from 0.01 to 1000")
	case *law != "chance" && *law != "even":
		return errors.New("-law must be chance or even")
	case !(*fast >= 0.01 && *fast <= 100):
		return errors.New("-fast must be from 0.01 to 100")
	case *runs < 2 || *runs > 1000000:
		return errors.New("-runs must be from 2 to 1000000")
	}

	rng := rand.New(rand.NewPCG(*seed, 1))
	wins := make([]int, *workers)
	firstSum, gapSum, close := 0.0, 0.0, 0
	gaps := make([]int, 21) // gaps by whole years; the last one holds 20 years and more
	for range *runs {
		winner, first, second := search(rng, *workers, *years, *law, *fast)
		wins[winner]++
		firstSum += first
		gap := second - first
		gapSum += gap
		gaps[int(min(gap, 20))]++
		if gap < 1 {
			close++
		}
	}
	n := float64(*runs)

	var text strings.Builder
	fmt.Fprintf(&text, "%d workers search for one answer. The mean time of one worker is %s years.\n", *workers, num(*years))
	if *fast == 1 {
		text.WriteString("All workers are equally good.\n")
	} else {
		fmt.Fprintf(&text, "Worker 1 is %s times as fast as each of the others.\n", num(*fast))
	}
	fmt.Fprintf(&text, "The search is played %d times.\n\n%-10s %8s %8s\n", *runs, "", "is first", "in 100")
	table := [][]string{{"worker", "times_first", "percent", "expected_percent"}}
	const shown = 20
	for i, count := range wins {
		expected := ""
		if *fast == 1 || *law == "chance" {
			expected = num(100 * share(*workers, *fast, i))
		}
		table = append(table, []string{strconv.Itoa(i + 1), strconv.Itoa(count), num(100 * float64(count) / n), expected})
		if i < shown {
			line := fmt.Sprintf("worker %-3d %8d %8.1f  %s", i+1, count, 100*float64(count)/n, strings.Repeat("#", int(math.Round(50*float64(count)/n))))
			text.WriteString(strings.TrimRight(line, " ") + "\n")
		}
	}
	if *workers > shown {
		fmt.Fprintf(&text, "and %d more workers\n", *workers-shown)
	}
	if *fast == 1 {
		fmt.Fprintf(&text, "\nEqual workers are each first in 1 run of %d, %.1f in 100.\n", *workers, 100/float64(*workers))
	} else if *law == "chance" {
		fmt.Fprintf(&text, "\nThe exact share of worker 1 is %.1f in 100.\n", 100*share(*workers, *fast, 0))
	}
	fmt.Fprintf(&text, "The first one has the answer after %.1f years in the mean.\nThe second one has it %.1f years later in the mean. In %.0f runs of 100 it is less than one year later.\n", firstSum/n, gapSum/n, 100*float64(close)/n)
	if *fast == 1 {
		text.WriteString("The one who is first in a run is not a better worker. Without that worker another one finds the answer.\n")
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F9/priority -workers %d -years %s -law %s -fast %s -runs %d -seed %d -out F9/priority/out\n",
		*workers, num(*years), *law, num(*fast), *runs, *seed)
	if err := writeCSV(filepath.Join(*out, "first.csv"), command, table); err != nil {
		return err
	}
	rows := [][]string{{"years_from", "runs"}}
	for y, count := range gaps {
		rows = append(rows, []string{strconv.Itoa(y), strconv.Itoa(count)})
	}
	if err := writeCSV(filepath.Join(*out, "gaps.csv"), command, rows); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "workers": *workers, "mean_years_of_one_worker": *years, "law": *law, "fast": *fast, "runs": *runs, "seed": *seed,
		"times_first": wins, "mean_years_to_the_first": num(firstSum / n), "mean_years_from_first_to_second": num(gapSum / n), "share_with_second_within_one_year": num(float64(close) / n),
	})
}

// search plays one story. Each worker draws a time, and the program looks for
// the two shortest ones.
func search(rng *rand.Rand, workers int, years float64, law string, fast float64) (winner int, first, second float64) {
	first, second = math.Inf(1), math.Inf(1)
	for i := range workers {
		t := years * rng.ExpFloat64()
		if law == "even" {
			t = 2 * years * rng.Float64()
		}
		if i == 0 {
			t /= fast
		}
		if t < first {
			winner, first, second = i, t, first
		} else if t < second {
			second = t
		}
	}
	return winner, first, second
}

// share is the exact chance of worker i to be first. For equal workers it is
// 1/n with each law of the times. When worker 1 is f times as fast and the
// chance is the same in each year, it is f/(f + n - 1) for worker 1 and
// 1/(f + n - 1) for each of the others.
func share(workers int, fast float64, i int) float64 {
	if i == 0 {
		return fast / (fast + float64(workers-1))
	}
	return 1 / (fast + float64(workers-1))
}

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
