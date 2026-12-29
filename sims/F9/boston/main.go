// Command boston asks if luck can explain a table of 1721. It is the simulation
// of F9, Chapter 12.
//
//	go run ./F9/boston -out F9/boston/out
//
// In Boston 5,759 people had smallpox in the usual way, and 844 of them died.
// Of 280 people who were inoculated, 6 died. Together these are 6,039 people
// and 850 deaths. The program deals the 850 deaths to the 6,039 people at
// random, as if the inoculation changed nothing, and counts how many deaths
// fall on the group of 280. It does this many times. Where does the real count
// of 6 lie?
//
// The number 280 is in Boylston's book of 1726: 244 people of his own and 36 of
// two other doctors. A study of 2008 counts 282, and later histories have 247.
// The flag -inoculated changes the number.
//
// The two groups of 1721 were not made by lot. So the program answers "is it
// luck?" and not "is it the inoculation?".
//
// The program writes deals.csv, result.txt and summary.json. With no -out it
// prints the result as text.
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
		fmt.Fprintln(os.Stderr, "boston:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("boston", flag.ContinueOnError)
	fs.SetOutput(w)
	inoculated := fs.Int("inoculated", 280, "the people who were inoculated")
	usual := fs.Int("usual", 5759, "the people who had smallpox in the usual way")
	died := fs.Int("died", 6, "the deaths among the inoculated people")
	usualDied := fs.Int("usual-died", 844, "the deaths among the others")
	deals := fs.Int("deals", 10000, "how many times the deaths are dealt at random")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *inoculated < 1 || *inoculated > 100000:
		return errors.New("-inoculated must be from 1 to 100000")
	case *usual < 1 || *usual > 100000:
		return errors.New("-usual must be from 1 to 100000")
	case *died < 0 || *died > *inoculated:
		return errors.New("-died must be from 0 to the number of inoculated people")
	case *usualDied < 0 || *usualDied > *usual:
		return errors.New("-usual-died must be from 0 to the number of the others")
	case *deals < 2 || *deals > 1000000:
		return errors.New("-deals must be from 2 to 1000000")
	}

	people, deaths := *inoculated+*usual, *died+*usualDied
	rng := rand.New(rand.NewPCG(*seed, 1))
	seen := make([]int, *inoculated+1)
	total, low, high, asFew := 0, *inoculated, 0, 0
	for range *deals {
		n := deal(rng, people, deaths, *inoculated)
		seen[n]++
		total += n
		low, high = min(low, n), max(high, n)
		if n <= *died {
			asFew++
		}
	}
	mean, sd := spread(people, deaths, *inoculated)
	chance := make([]float64, *inoculated+1)
	exact := 0.0
	for n := range chance {
		chance[n] = exactly(people, deaths, *inoculated, n)
		if n <= *died {
			exact += chance[n]
		}
	}
	found := float64(total) / float64(*deals)

	var text strings.Builder
	fmt.Fprintf(&text, "%d people were inoculated, and %d died: %.1f in 100.\n", *inoculated, *died, 100*float64(*died)/float64(*inoculated))
	fmt.Fprintf(&text, "%d people had smallpox in the usual way, and %d died: %.1f in 100.\n\n", *usual, *usualDied, 100*float64(*usualDied)/float64(*usual))
	fmt.Fprintf(&text, "Now chance deals the %d deaths to all %d people, %d times.\nDeaths that fall on the group of %d:\n\n", deaths, people, *deals, *inoculated)
	text.WriteString(drawing(seen, min(low, *died), max(high, *died), *died))
	fmt.Fprintf(&text, "\nmean of the deals %.2f, exact mean %.2f, standard deviation %.2f\n", found, mean, sd)
	fmt.Fprintf(&text, "fewest deaths in a deal %d, most %d\n", low, high)
	fmt.Fprintf(&text, "deals with %d deaths or fewer: %d of %d\n", *died, asFew, *deals)
	fmt.Fprintf(&text, "exact chance of %d deaths or fewer: %s\n", *died, inWords(exact))
	text.WriteString("\nThis answers one question: is it luck? The two groups were not made by lot.\nThe inoculated people could be younger, richer or better nursed than the others.\nSo the program cannot say that the inoculation was the cause.\n")
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F9/boston -inoculated %d -usual %d -died %d -usual-died %d -deals %d -seed %d -out F9/boston/out\n",
		*inoculated, *usual, *died, *usualDied, *deals, *seed)
	rows := [][]string{{"deaths_in_the_group", "deals", "expected"}}
	for n, count := range seen {
		if e := float64(*deals) * chance[n]; count > 0 || e >= 0.5 {
			rows = append(rows, []string{strconv.Itoa(n), strconv.Itoa(count), num(e)})
		}
	}
	if err := writeCSV(filepath.Join(*out, "deals.csv"), command, rows); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "inoculated": *inoculated, "usual_way": *usual, "died_inoculated": *died, "died_usual_way": *usualDied,
		"people": people, "deaths": deaths, "deals": *deals, "seed": *seed,
		"mean_of_the_deals": num(found), "exact_mean": num(mean), "standard_deviation": num(sd),
		"fewest_in_a_deal": low, "most_in_a_deal": high, "deals_with_so_few": asFew, "exact_chance_of_so_few": num(exact),
	})
}

// deal gives the deaths to the people at random, without looking who they are,
// and counts those that fall on the group. It goes through the people of the
// group one by one: the next person gets a death with the chance "deaths left
// over people left".
func deal(rng *rand.Rand, people, deaths, group int) int {
	left := deaths
	for i := range group {
		if rng.IntN(people-i) < left {
			left--
		}
	}
	return deaths - left
}

// spread is the mean and the standard deviation of the deaths in the group (the
// hypergeometric distribution).
func spread(people, deaths, group int) (mean, sd float64) {
	n, share := float64(group), float64(deaths)/float64(people)
	mean = n * float64(deaths) / float64(people)
	return mean, math.Sqrt(n * share * (1 - share) * float64(people-group) / float64(people-1))
}

// exactly is the chance of n deaths in the group: the ways to choose n of the
// dead and the rest of the group from the living, over all ways to choose the
// group.
func exactly(people, deaths, group, n int) float64 {
	if n > deaths || group-n > people-deaths {
		return 0
	}
	return math.Exp(ways(deaths, n) + ways(people-deaths, group-n) - ways(people, group))
}

// ways is the logarithm of the number of ways to choose k of n.
func ways(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c
}

// drawing shows the deals as bars, five numbers of deaths in each row. The row
// with the real count has a mark.
func drawing(seen []int, low, high, real int) string {
	most := 0
	rows := map[int]int{}
	for n, count := range seen {
		rows[n/5] += count
		most = max(most, rows[n/5])
	}
	var b strings.Builder
	for r := low / 5; r <= high/5; r++ {
		mark := ""
		if r == real/5 {
			mark = fmt.Sprintf("  <- the real count, %d", real)
		}
		line := fmt.Sprintf("%4d to %-4d %6d  %s%s", 5*r, 5*r+4, rows[r], strings.Repeat("#", int(math.Ceil(50*float64(rows[r])/float64(most)))), mark)
		b.WriteString(strings.TrimRight(line, " ") + "\n")
	}
	return b.String()
}

// inWords writes a chance for a reader: in 100, or as one in so many.
func inWords(p float64) string {
	switch {
	case p >= 0.01:
		return fmt.Sprintf("%.0f in 100", 100*p)
	case p > 0:
		return "about 1 in " + thousands(1/p)
	}
	return "0"
}

// thousands writes a large number with two digits that count, and with commas.
func thousands(x float64) string {
	if x >= 1e18 {
		return fmt.Sprintf("%.1e", x)
	}
	step := math.Pow(10, max(0, math.Floor(math.Log10(x))-1))
	s := strconv.FormatFloat(math.Round(x/step)*step, 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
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
