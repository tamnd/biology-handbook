// Command fair shares a few places among more people in four ways and counts
// how often each person gets a place. It is the simulation of F11, Chapter 2.
//
//	go run ./F11/fair -out F11/fair/out
//
// The four ways are a lot, the same lot with the names in another order, a
// queue in which people who live near come early, and a committee that gives
// extra weight to group A. With a lot each person gets a place with chance
// k/n, for k places and n people, whatever the order of the names.
//
// For a small number of people the program also lists all groups of k people
// and counts in how many of them each person stands, with no chance at all.
//
// The people, the distances and the weights are invented. The program counts;
// it does not say which way is right.
//
// It writes shares.csv, groups.csv, result.txt and summary.json. With no -out
// it prints the result as text.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"sort"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fair:", err)
		os.Exit(1)
	}
}

const (
	mostListed = 7  // all groups are listed for up to 7 people
	step       = 10 // person 1 lives 10 minutes away, person 2 lives 20 minutes away, and so on
)

var ways = []string{"lot", "lot, other order", "queue", "committee"}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("fair", flag.ContinueOnError)
	fs.SetOutput(w)
	people := fs.Int("people", 10, "the number of people")
	places := fs.Int("places", 3, "the number of places")
	weight := fs.Float64("weight", 3, "the weight that the committee gives to a person of group A; group B has weight 1")
	late := fs.Float64("late", 60, "a person leaves home at a random time within so many minutes")
	rounds := fs.Int("rounds", 100000, "the number of rounds for each way")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *people < 2 || *people > 50:
		return errors.New("-people must be from 2 to 50")
	case *places < 1 || *places >= *people:
		return errors.New("-places must be from 1 to one less than the number of people")
	case !(*weight >= 0.01 && *weight <= 100):
		return errors.New("-weight must be from 0.01 to 100")
	case !(*late >= 0 && *late <= 100000):
		return errors.New("-late must be from 0 to 100000")
	case *rounds < 100 || *rounds > 1000000:
		return errors.New("-rounds must be from 100 to 1000000")
	}

	n, k := *people, *places
	names := inOrder(n)
	weights := committeeWeights(n, *weight)
	rng := rand.New(rand.NewPCG(*seed, 1))
	won := [][]int{
		play(*rounds, n, func() []int { return lot(names, k, rng.IntN) }),
		play(*rounds, n, func() []int { return lot(backwards(names), k, rng.IntN) }),
		play(*rounds, n, func() []int { return queue(rng, n, k, *late) }),
		play(*rounds, n, func() []int { return committee(rng, weights, k) }),
	}
	fairShare := float64(k) / float64(n)
	limit := 4 * math.Sqrt(fairShare*(1-fairShare)/float64(*rounds))

	var text strings.Builder
	fmt.Fprintf(&text, "%d invented people and %d places. With a lot each person has the chance %d/%d = %.4f.\n", n, k, k, n, fairShare)
	fmt.Fprintf(&text, "Person 1 lives %d minutes away, person 2 lives %d minutes away, and so on.\nFor the committee a person of group A has weight %g, and a person of group B has weight 1.\n\n", step, 2*step, *weight)
	fmt.Fprintf(&text, "The share of %s rounds in which each person gets a place:\n\n", thousands(*rounds))
	fmt.Fprintf(&text, "person  group       lot  lot, other order     queue  committee\n")
	table := [][]string{{"person", "group", "minutes_away", "lot", "lot_other_order", "queue", "committee", "fair_share"}}
	for i := range n {
		share := func(way int) float64 { return float64(won[way][i]) / float64(*rounds) }
		fmt.Fprintf(&text, "%6d  %5s  %8.4f  %16.4f  %8.4f  %9.4f\n", i+1, group(i), share(0), share(1), share(2), share(3))
		table = append(table, []string{strconv.Itoa(i + 1), group(i), strconv.Itoa(step * (i + 1)), num(share(0)), num(share(1)), num(share(2)), num(share(3)), num(fairShare)})
	}
	fmt.Fprintf(&text, "\nFour standard errors are %.4f. How many of the %d people are farther than this from %d/%d?\n", limit, n, k, n)
	far := map[string]int{}
	for way, name := range ways {
		far[name] = farFrom(won[way], *rounds, fairShare, limit)
		fmt.Fprintf(&text, "  %-17s %d\n", name+":", far[name])
	}

	// A larger number of people would give a long list, so it has a small example.
	ln, lk := n, k
	if n > mostListed {
		ln, lk = 5, 2
	}
	list := groups(ln, lk)
	stands := standsIn(list, ln)
	fmt.Fprintf(&text, "\nWith no chance at all: all groups of %d among %d people.\n\n%s\n", lk, ln, drawing(list))
	fmt.Fprintf(&text, "There are %d groups, and each person stands in %s of them. This is the share %s.\n", len(list), oneNumber(stands), big.NewRat(int64(stands[0]), int64(len(list))).RatString())
	if ln != n {
		fmt.Fprintf(&text, "In the same way, %d people have %s groups of %d, and each person stands in %s of them: %s.\n", n, choose(n, k), k, choose(n-1, k-1), new(big.Rat).SetFrac(choose(n-1, k-1), choose(n, k)).RatString())
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F11/fair -people %d -places %d -weight %g -late %g -rounds %d -seed %d -out F11/fair/out\n", n, k, *weight, *late, *rounds, *seed)
	if err := writeCSV(filepath.Join(*out, "shares.csv"), command, table); err != nil {
		return err
	}
	listed := [][]string{{"person", "groups_with_this_person", "all_groups"}}
	for i, s := range stands {
		listed = append(listed, []string{strconv.Itoa(i + 1), strconv.Itoa(s), strconv.Itoa(len(list))})
	}
	if err := writeCSV(filepath.Join(*out, "groups.csv"), fmt.Sprintf("# counted, with no chance: all groups of %d among %d people\n", lk, ln), listed); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "people": n, "places": k, "weight_of_group_a": *weight, "late_minutes": *late, "rounds": *rounds, "seed": *seed,
		"fair_share": num(fairShare), "four_standard_errors": num(limit), "people_far_from_the_fair_share": far,
	})
}

// People have the numbers 0, 1, 2 and so on in the program, and 1, 2, 3 and so
// on in the output.

func inOrder(n int) []int {
	names := make([]int, n)
	for i := range names {
		names[i] = i
	}
	return names
}

func backwards(names []int) []int {
	other := make([]int, len(names))
	for i, name := range names {
		other[len(names)-1-i] = name
	}
	return other
}

// group puts every second person in group A.
func group(person int) string {
	if person%2 == 0 {
		return "A"
	}
	return "B"
}

// lot puts one slip for each name into a bowl and takes k slips, one after the
// other. pick(m) gives the place of the slip that is taken when m slips are
// left.
func lot(names []int, k int, pick func(m int) int) []int {
	bowl := append([]int(nil), names...)
	var taken []int
	for range k {
		i := pick(len(bowl))
		taken = append(taken, bowl[i])
		bowl = append(bowl[:i], bowl[i+1:]...)
	}
	return taken
}

// queue gives the places to the first k people who arrive. Each person leaves
// home at a random time, and the way is longer for people who live far away.
func queue(rng *rand.Rand, n, k int, late float64) []int {
	arrives := make([]float64, n)
	for i := range arrives {
		arrives[i] = step*float64(i+1) + late*rng.Float64()
	}
	line := inOrder(n)
	sort.Slice(line, func(a, b int) bool { return arrives[line[a]] < arrives[line[b]] })
	return line[:k]
}

func committeeWeights(n int, weight float64) []float64 {
	weights := make([]float64, n)
	for i := range weights {
		weights[i] = 1
		if group(i) == "A" {
			weights[i] = weight
		}
	}
	return weights
}

// committee gives the places one after the other. For each place the chance of
// a person who has none is as large as the weight of this person.
func committee(rng *rand.Rand, weights []float64, k int) []int {
	left := append([]float64(nil), weights...)
	var taken []int
	for range k {
		sum := 0.0
		for _, x := range left {
			sum += x
		}
		at, last := rng.Float64()*sum, 0
		for i, x := range left {
			if x == 0 {
				continue
			}
			last = i
			if at -= x; at < 0 {
				break
			}
		}
		taken = append(taken, last)
		left[last] = 0
	}
	return taken
}

// play counts in how many rounds each person gets a place.
func play(rounds, n int, round func() []int) []int {
	won := make([]int, n)
	for range rounds {
		for _, person := range round() {
			won[person]++
		}
	}
	return won
}

// farFrom counts the people whose share is farther from the fair share than
// the limit.
func farFrom(won []int, rounds int, fairShare, limit float64) int {
	far := 0
	for _, x := range won {
		if math.Abs(float64(x)/float64(rounds)-fairShare) > limit {
			far++
		}
	}
	return far
}

// groups lists all groups of k among n people.
func groups(n, k int) [][]int { return groupsFrom(0, n, k) }

// groupsFrom lists the groups of k whose first person is at least from.
func groupsFrom(from, n, k int) [][]int {
	if k == 0 {
		return [][]int{nil}
	}
	var all [][]int
	for first := from; first <= n-k; first++ {
		for _, rest := range groupsFrom(first+1, n, k-1) {
			all = append(all, append([]int{first}, rest...))
		}
	}
	return all
}

// standsIn counts for each person the groups with this person.
func standsIn(list [][]int, n int) []int {
	stands := make([]int, n)
	for _, g := range list {
		for _, person := range g {
			stands[person]++
		}
	}
	return stands
}

// choose is the number of groups of k among n people.
func choose(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// drawing writes the groups with ten in a line.
func drawing(list [][]int) string {
	var b strings.Builder
	for i, g := range list {
		b.WriteString("  ")
		for _, person := range g {
			b.WriteString(strconv.Itoa(person + 1))
		}
		if i%10 == 9 || i == len(list)-1 {
			b.WriteString("\n")
		}
	}
	return b.String()
}

// oneNumber writes the number that all people share, or all numbers when they
// differ.
func oneNumber(xs []int) string {
	for _, x := range xs {
		if x != xs[0] {
			return fmt.Sprint(xs)
		}
	}
	return strconv.Itoa(xs[0])
}

func thousands(n int) string {
	s := strconv.Itoa(n)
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
