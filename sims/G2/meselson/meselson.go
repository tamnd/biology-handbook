package main

import (
	"fmt"
	"math/rand/v2"
	"strconv"
	"strings"
)

// The densities in g/cm³ of E. coli DNA with light nitrogen, and the step from
// there to heavy DNA (Meselson and Stahl 1958, meselson1958 in refs/).
const (
	lightDensity = 1.710
	densityStep  = 0.014
)

// A strand is a row of pieces, and true means heavy. A strand never changes
// after it is made, so two helices may hold the same one.
type strand []bool

// A helix is two strands that lie side by side.
type helix [2]strand

// even makes a strand with the same weight in each piece.
func even(pieces int, heavy bool) strand {
	s := make(strand, pieces)
	for i := range s {
		s[i] = heavy
	}
	return s
}

// heavyShare gives the share of heavy pieces, from 0 to 1.
func heavyShare(strands ...strand) float64 {
	heavy, all := 0, 0
	for _, s := range strands {
		all += len(s)
		for _, piece := range s {
			if piece {
				heavy++
			}
		}
	}
	return float64(heavy) / float64(all)
}

// A model copies one helix and gives the two helices that are there afterwards.
type model struct {
	name string
	copy func(old helix, food bool, rng *rand.Rand) (helix, helix)
}

var models = []model{
	{"semiconservative", semiconservative},
	{"conservative", conservative},
	{"dispersive", dispersive},
}

func semiconservative(old helix, food bool, _ *rand.Rand) (helix, helix) {
	fresh := even(len(old[0]), food)
	return helix{old[0], fresh}, helix{fresh, old[1]}
}

func conservative(old helix, food bool, _ *rand.Rand) (helix, helix) {
	fresh := even(len(old[0]), food)
	return old, helix{fresh, fresh}
}

// dispersive gives each old piece a new partner, as the first model does. But
// the old strands are cut between all pieces, so a coin decides for each piece
// which of the two old ones goes to the first helix.
func dispersive(old helix, food bool, rng *rand.Rand) (helix, helix) {
	var one, two helix
	for side := range 2 {
		one[side], two[side] = even(len(old[0]), food), even(len(old[0]), food)
	}
	for i := range old[0] {
		if rng.IntN(2) == 0 {
			one[0][i], two[1][i] = old[0][i], old[1][i]
		} else {
			two[0][i], one[1][i] = old[0][i], old[1][i]
		}
	}
	return one, two
}

// bands says how the DNA of one sample spreads in the tube. All numbers but
// the first are shares from 0 to 1.
type bands struct {
	helices                       int
	heavy, hybrid, between, light float64 // of the helices
	mean                          float64 // the heavy share of all the DNA
	// The strands after heating, which parts the two strands of a helix.
	heavyStrands, mixedStrands, lightStrands float64
	tube                                     [21]float64 // the helices by weight, light on the left
}

func look(sample []helix) bands {
	b := bands{helices: len(sample)}
	each := 1 / float64(len(sample))
	for _, h := range sample {
		x := heavyShare(h[0], h[1])
		switch x {
		case 0:
			b.light += each
		case 0.5:
			b.hybrid += each
		case 1:
			b.heavy += each
		default:
			b.between += each
		}
		b.mean += x * each
		b.tube[int(x*20+0.5)] += each
		for _, s := range h {
			switch heavyShare(s) {
			case 0:
				b.lightStrands += each / 2
			case 1:
				b.heavyStrands += each / 2
			default:
				b.mixedStrands += each / 2
			}
		}
	}
	return b
}

// A setup is what the flags say.
type setup struct {
	heavy   bool   // the DNA at the start
	food    string // H or L for each round
	helices int
	pieces  int
	seed    uint64
}

// grow copies the DNA round by round and looks at the bands at the start and
// after each round.
func grow(m model, s setup) []bands {
	rng := rand.New(rand.NewPCG(s.seed, 1))
	first := even(s.pieces, s.heavy)
	sample := make([]helix, s.helices)
	for i := range sample {
		sample[i] = helix{first, first}
	}
	seen := []bands{look(sample)}
	for _, food := range s.food {
		next := make([]helix, 0, 2*len(sample))
		for _, old := range sample {
			one, two := m.copy(old, food == 'H', rng)
			next = append(next, one, two)
		}
		sample = next
		seen = append(seen, look(sample))
	}
	return seen
}

// picture draws the tube as a line of 21 signs, with light DNA on the left.
func (b bands) picture() string {
	line := ""
	for _, share := range b.tube {
		switch {
		case share == 0:
			line += "-"
		case share < 0.1:
			line += "."
		case share < 0.4:
			line += "o"
		default:
			line += "#"
		}
	}
	return "[" + line + "]"
}

// study runs the three models and writes the text and the tables.
func study(s setup) result {
	var text strings.Builder
	start := "light"
	if s.heavy {
		start = "heavy"
	}
	fmt.Fprintf(&text, "Double helices at the start: %d, each with two %s strands. Food of the rounds: %s (H heavy, L light).\n", s.helices, start, s.food)
	fmt.Fprintln(&text, "The numbers are shares of the helices, and after heating shares of the strands.")
	fmt.Fprintln(&text, "The tube has light DNA on the left and heavy DNA on the right. # is a share of 0.4 or more, o of 0.1 or more, . is less.")

	rows := [][]string{{"model", "round", "food", "helices", "heavy", "hybrid", "between", "light", "mean_heavy_share", "mean_density_g_per_cm3",
		"heavy_strands", "mixed_strands", "light_strands"}}
	summary := map[string]any{"simulated": true, "seed": s.seed, "start": start, "medium": s.food, "helices": s.helices, "pieces": s.pieces}
	for _, m := range models {
		fmt.Fprintf(&text, "\n%s\n", m.name)
		fmt.Fprintln(&text, "                                                        | after heating")
		fmt.Fprintln(&text, "round food helices   heavy  hybrid between   light density | heavy  mixed  light | tube")
		seen := grow(m, s)
		for round, b := range seen {
			food := "-"
			if round > 0 {
				food = s.food[round-1 : round]
			}
			density := lightDensity + densityStep*b.mean
			fmt.Fprintf(&text, "%5d %4s %7d %7.4f %7.4f %7.4f %7.4f  %.4f | %.3f  %.3f  %.3f | %s\n", round, food, b.helices,
				b.heavy, b.hybrid, b.between, b.light, density, b.heavyStrands, b.mixedStrands, b.lightStrands, b.picture())
			rows = append(rows, []string{m.name, strconv.Itoa(round), food, strconv.Itoa(b.helices), number(b.heavy), number(b.hybrid),
				number(b.between), number(b.light), number(b.mean), fmt.Sprintf("%.4f", density), number(b.heavyStrands), number(b.mixedStrands), number(b.lightStrands)})
		}
		last := seen[len(seen)-1]
		summary[m.name] = map[string]any{"helices": last.helices, "heavy": short(last.heavy), "hybrid": short(last.hybrid),
			"between": short(last.between), "light": short(last.light), "mean_heavy_share": short(last.mean)}
	}

	if light := lightRounds(s); light > 0 {
		fmt.Fprintf(&text, "\nThe count of strands says: after n rounds in light food the hybrid share is 2/2^n.\n")
		seen := grow(models[0], s)
		for n := 1; n <= light; n++ {
			b := seen[len(s.food)-light+n]
			fmt.Fprintf(&text, "n = %d: 2/2^n = %.4f, and the semiconservative model gives %.4f\n", n, 2/float64(int(1)<<n), b.hybrid)
		}
	}
	return result{text: text.String(), tables: map[string][][]string{"bands.csv": rows}, summary: summary}
}

// lightRounds gives the number of rounds in light food when all the DNA is
// heavy before them, and 0 in each other case.
func lightRounds(s setup) int {
	light := strings.TrimLeft(s.food, "H")
	if !s.heavy || strings.Contains(light, "H") {
		return 0
	}
	return len(light)
}
