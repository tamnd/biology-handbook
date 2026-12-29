// Command carbonatom follows one carbon atom from pool to pool: air, plants,
// soil, the surface of the sea and the deep sea. It is the simulation of L1,
// Chapter 16.
//
//	go run ./L1/carbonatom -out L1/carbonatom/out
//
// Each pool holds an amount of carbon, and carbon flows from pool to pool. An
// atom does not remember how long it has been in a pool. In each short time it
// has the same chance to leave, the flow out of the pool divided by the pool. So
// its mean stay is the pool divided by the flow, the residence time. When it
// leaves, each way out has a chance in proportion to its flow.
//
// The pools and the flows are those of the natural carbon cycle about the year
// 1750, before industry, from Figure 5.12 of the Sixth Assessment Report of the
// IPCC (Canadell and co-workers 2021, doi:10.1017/9781009157896.007). At that
// time the cycle was close to balance. The figure gives one number for all that
// land gives back to the air, 111.1. The program splits it with the share 0.46
// of photosynthesis that forests keep as growth (Collalti and Prentice 2019,
// doi:10.1093/treephys/tpz034). The small flows of rivers, volcanoes, rocks and
// sediments, 2.5 or less, are left out, and so each pool is in exact balance.
//
// It writes pools.csv (each pool with its residence time and the time that the
// atom spent there), flows.csv, diary.csv (the first 30 stays of the atom),
// where.csv (where 10,000 atoms are that all start in one pool) and
// summary.json. With no -out it prints one line for each pool. One seed gives
// one result.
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

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "carbonatom:", err)
		os.Exit(1)
	}
}

const (
	air = iota
	plants
	soil
	surface
	deep
	pools
)

var names = [pools]string{"air", "plants", "soil", "surface", "deep"}

const listStays = 30 // the stays in diary.csv

// cycle holds the pools in billions of tonnes of carbon, and the flows from pool
// to pool in billions of tonnes of carbon a year.
type cycle struct {
	pool [pools]float64
	flow [pools][pools]float64
}

// before1750 is the natural cycle. The sources stand at each number.
func before1750() cycle {
	var c cycle
	c.pool = [pools]float64{
		air:     591,   // IPCC, Figure 5.12: atmosphere, with no human part
		plants:  450,   // vegetation
		soil:    1700,  // soils, with no permafrost
		surface: 900,   // surface ocean
		deep:    37100, // intermediate and deep sea
	}
	c.flow[air][plants] = 113 // gross photosynthesis on land
	c.flow[plants][soil] = 52 // 0.46 x 113: what plants keep as growth, and later lose as dead leaves, roots and wood
	c.flow[plants][air] = 61  // the rest: plants breathe it out
	c.flow[soil][air] = 52    // the life of the soil breathes it out, so that the soil is in balance
	c.flow[air][surface] = 54 // gas exchange of the sea; the figure has 54.0 down and 54.6 up
	c.flow[surface][air] = 54
	c.flow[surface][deep] = 275 // 264 with sinking water and 11 with sinking remains of life
	c.flow[deep][surface] = 275 // rising water
	return c
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("carbonatom", flag.ContinueOnError)
	fs.SetOutput(w)
	years := fs.Float64("years", 1000000, "the years for which one atom is followed")
	start := fs.String("start", "air", "the pool in which the atoms start: air, plants, soil, surface or deep")
	living := fs.Float64("plants", 450, "the carbon in plants, in billions of tonnes")
	atoms := fs.Int("atoms", 10000, "the atoms in where.csv")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line for each pool")
	if err := fs.Parse(args); err != nil {
		return err
	}
	from := slices.Index(names[:], *start)
	if from < 0 {
		return errors.New("-start must be air, plants, soil, surface or deep")
	}
	if !(*years >= 1000 && *years <= 1e9) || !(*living >= 1 && *living <= 10000) || *atoms < 1 || *atoms > 1000000 {
		return errors.New("-years must be from 1000 to 1e9, -plants from 1 to 10,000 and -atoms from 1 to 1,000,000")
	}
	c := before1750()
	c.pool[plants] = *living

	var visits [pools]int
	var spent [pools]float64
	var away []float64 // the times from leaving the air to coming back
	diary, left := [][]string{{"stay", "from_year", "to_year", "pool", "years_there"}}, -1.0
	c.walk(rand.New(rand.NewPCG(*seed, 1)), from, *years, func(p int, at, stay float64, whole bool) {
		spent[p] += stay
		if whole {
			visits[p]++
			if len(diary) <= listStays {
				diary = append(diary, []string{strconv.Itoa(len(diary)), num(at), num(at + stay), names[p], num(stay)})
			}
		}
		if p == air {
			if left >= 0 {
				away = append(away, at-left)
			}
			left = at + stay
		}
	})
	slices.Sort(away)
	mean, middle, total := 0.0, 0.0, c.total()
	if len(away) > 0 {
		for _, t := range away {
			mean += t / float64(len(away))
		}
		middle = away[len(away)/2]
	}
	exactAway := (total - c.pool[air]) / c.out(air)
	stay := func(p int) float64 { // the mean of the whole stays, and of the last one that the end cuts
		return spent[p] / float64(max(visits[p], 1))
	}
	if *out == "" {
		for p, name := range names {
			fmt.Fprintf(w, "%-8s %6g billion tonnes, out %3g a year: residence time %.4g years; %d stays with a mean of %.4g years; %.3f percent of the time (share of the carbon %.3f)\n", name, c.pool[p], c.out(p), c.residence(p), visits[p], stay(p), 100*spent[p] / *years, 100*c.pool[p]/total)
		}
		fmt.Fprintf(w, "away from the air %d times: half of them shorter than %.4g years, mean %.4g years (exact %.4g)\n", len(away), middle, mean, exactAway)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from the pools and flows of about 1750 in Figure 5.12 of the IPCC (2021): go run ./L1/carbonatom -years %g -start %s -plants %g -atoms %d -seed %d -out L1/carbonatom/out\n", *years, *start, *living, *atoms, *seed)
	table := [][]string{{"pool", "carbon_gt", "flow_out_gt_per_year", "residence_time_years", "stays", "mean_stay_years", "percent_of_the_time", "percent_of_the_carbon"}}
	flows := [][]string{{"from", "to", "gt_per_year", "chance_of_this_way"}}
	list := map[string]any{}
	for p, name := range names {
		table = append(table, []string{name, num(c.pool[p]), num(c.out(p)), num(c.residence(p)), strconv.Itoa(visits[p]), num(stay(p)), num(100 * spent[p] / *years), num(100 * c.pool[p] / total)})
		list[name] = map[string]any{"carbon": c.pool[p], "residence_time": round(c.residence(p)), "stays": visits[p], "mean_stay": round(stay(p)), "percent_of_the_time": round(100 * spent[p] / *years), "percent_of_the_carbon": round(100 * c.pool[p] / total)}
		for q, f := range c.flow[p] {
			if f > 0 {
				flows = append(flows, []string{name, names[q], num(f), num(f / c.out(p))})
			}
		}
	}
	times := []float64{0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000}
	found, exact := c.where(rand.New(rand.NewPCG(*seed, 2)), from, *atoms, times), c.exact(from, times)
	where := [][]string{{"years"}}
	for _, name := range names {
		where[0] = append(where[0], name, "exact_"+name)
	}
	for i, t := range times {
		row := []string{num(t)}
		for p := range names {
			row = append(row, strconv.Itoa(found[i][p]), num(exact[i][p]*float64(*atoms)))
		}
		where = append(where, row)
	}
	for name, rows := range map[string][][]string{"pools.csv": table, "flows.csv": flows, "diary.csv": diary, "where.csv": where} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "source": "doi:10.1017/9781009157896.007, Figure 5.12, natural cycle about 1750", "seed": *seed, "years": *years, "start": *start, "atoms": *atoms, "carbon_in_all_pools": total, "pools": list,
		"times_away_from_the_air": len(away), "median_time_away": round(middle), "mean_time_away": round(mean), "exact_mean_time_away": round(exactAway),
	})
}

// total is the carbon in all pools.
func (c cycle) total() float64 {
	sum := 0.0
	for _, x := range c.pool {
		sum += x
	}
	return sum
}

// out is the sum of the flows out of a pool.
func (c cycle) out(p int) float64 {
	sum := 0.0
	for _, f := range c.flow[p] {
		sum += f
	}
	return sum
}

// residence is the pool divided by the flow out of it, in years.
func (c cycle) residence(p int) float64 { return c.pool[p] / c.out(p) }

// walk follows one atom from the start of a stay in a pool. It calls see for
// each stay, with the pool, the time at which the stay begins and its length.
// The end cuts the last stay, and then whole is false.
func (c cycle) walk(rng *rand.Rand, p int, years float64, see func(p int, at, stay float64, whole bool)) {
	for t := 0.0; ; {
		stay := rng.ExpFloat64() * c.residence(p)
		if t+stay >= years {
			see(p, t, years-t, false)
			return
		}
		see(p, t, stay, true)
		t += stay
		x, next := rng.Float64()*c.out(p), p
		for q, f := range c.flow[p] {
			if f > 0 {
				next = q
				if x < f {
					break
				}
				x -= f
			}
		}
		p = next
	}
}

// where follows many atoms from one pool, and counts the atoms in each pool at
// each of the times.
func (c cycle) where(rng *rand.Rand, from, atoms int, times []float64) [][pools]int {
	count := make([][pools]int, len(times))
	for range atoms {
		i := 0
		c.walk(rng, from, times[len(times)-1]*(1+1e-9)+1e-9, func(p int, at, stay float64, _ bool) {
			for i < len(times) && times[i] < at+stay {
				count[i][p]++
				i++
			}
		})
	}
	return count
}

// exact gives the chance that an atom is in each pool at each of the times. It
// solves the equations of the flows: a pool with the share x of the atoms gives
// x times flow/pool to the next pool each year.
func (c cycle) exact(from int, times []float64) [][pools]float64 {
	y := make([]float64, pools)
	y[from] = 1
	change := func(_ float64, y []float64) []float64 {
		z := make([]float64, pools)
		for p := range pools {
			for q, f := range c.flow[p] {
				z[p] -= y[p] * f / c.pool[p]
				z[q] += y[p] * f / c.pool[p]
			}
		}
		return z
	}
	fastest := 0.0
	for p := range pools {
		fastest = max(fastest, 1/c.residence(p))
	}
	last, list := 0.0, [][pools]float64(nil)
	for _, t := range times {
		if t > last {
			run := ode.Solve(change, last, y, t, int(math.Ceil((t-last)*fastest*20)))
			y, last = run[len(run)-1].Y, t
		}
		list = append(list, [pools]float64(y))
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
