package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// around gives the mean of the list and the standard error of the mean.
func around(list []float64) (mean, se float64) {
	n := float64(len(list))
	for _, x := range list {
		mean += x / n
	}
	for _, x := range list {
		se += (x - mean) * (x - mean)
	}
	return mean, math.Sqrt(se / (n - 1) / n)
}

// As much carbon comes into each pool as goes out. Land gives back 113, close to
// the 111.1 of the source and the 1.9 that the rivers take. The residence times
// are worked by hand.
func TestBalance(t *testing.T) {
	c := before1750()
	for p, name := range names {
		in := 0.0
		for q := range pools {
			in += c.flow[q][p]
		}
		if in != c.out(p) {
			t.Errorf("%s: %g in and %g out", name, in, c.out(p))
		}
	}
	if back := c.flow[plants][air] + c.flow[soil][air]; back != 111.1+1.9 {
		t.Errorf("land gives back %g", back)
	}
	if c.total() != 40741 {
		t.Errorf("the pools hold %g", c.total())
	}
	for p, want := range [pools]float64{3.539, 3.982, 32.69, 2.736, 134.9} {
		if math.Abs(c.residence(p)-want) > 5e-4*want {
			t.Errorf("%s: %g years, want %g", names[p], c.residence(p), want)
		}
	}
}

// The mean stay in each pool is the pool divided by the flow, over an atom that
// walks for 20 million years. A stay has an exponential distribution, so the
// standard error of the mean of n stays is the residence time over the root of
// n, and e^(-1) of the stays are longer than the residence time.
func TestStays(t *testing.T) {
	c := before1750()
	var stays, long [pools]float64
	var years [pools]float64
	c.walk(source(1), air, 2e7, func(p int, _, stay float64, whole bool) {
		if whole {
			stays[p]++
			years[p] += stay
			if stay > c.residence(p) {
				long[p]++
			}
		}
	})
	for p, name := range names {
		mean, n, want := years[p]/stays[p], stays[p], c.residence(p)
		t.Logf("%s: %.0f stays, mean %.4f years, pool over flow %.4f", name, n, mean, want)
		if math.Abs(mean-want) > limit*want/math.Sqrt(n) {
			t.Errorf("%s: mean stay %g years, want %g", name, mean, want)
		}
		if q := math.Exp(-1); math.Abs(long[p]/n-q) > limit*math.Sqrt(q*(1-q)/n) {
			t.Errorf("%s: the share %g of the stays is long, want %g", name, long[p]/n, q)
		}
	}
}

// The long-run share of time in each pool is the share of the carbon in it. The
// test follows 2,000 atoms for 20,000 years each. Each starts in a pool that
// chance picks by the carbon in it, so the mean of the share is exact.
func TestShareOfTime(t *testing.T) {
	c, rng := before1750(), source(2)
	var list [pools][]float64
	for range 2000 {
		x, from := rng.Float64()*c.total(), 0
		for from < pools-1 && x >= c.pool[from] {
			x -= c.pool[from]
			from++
		}
		var spent [pools]float64
		c.walk(rng, from, 20000, func(p int, _, stay float64, _ bool) { spent[p] += stay / 20000 })
		for p := range names {
			list[p] = append(list[p], spent[p])
		}
	}
	for p, name := range names {
		mean, se := around(list[p])
		want := c.pool[p] / c.total()
		t.Logf("%s: %.5f of the time, %.5f of the carbon (standard error %.5f)", name, mean, want, se)
		if math.Abs(mean-want) > limit*se {
			t.Errorf("%s: the share of time %g, want %g", name, mean, want)
		}
	}
}

// An atom that leaves the air is away for (all the carbon - the carbon in the
// air)/(the flow out of the air) years on average.
func TestTimeAway(t *testing.T) {
	c := before1750()
	var away []float64
	left := -1.0
	c.walk(source(3), air, 2e7, func(p int, at, stay float64, _ bool) {
		if p == air {
			if left >= 0 {
				away = append(away, at-left)
			}
			left = at + stay
		}
	})
	mean, se := around(away)
	want := (40741.0 - 591) / 167
	t.Logf("%d times away, mean %.1f years, exact %.1f (standard error %.1f)", len(away), mean, want, se)
	if math.Abs(mean-want) > limit*se {
		t.Errorf("away for %g years, want %g", mean, want)
	}
}

// The atoms from one pool are where the equations of the flows say, for 200,000
// atoms from each pool. The limit of 4 standard errors holds for large counts
// only, so the test compares the counts whose expected number is at least 100.
// The shares add up to 1, and after 20,000 years the start is forgotten.
func TestWhere(t *testing.T) {
	const atoms = 200000
	compared := 0
	c, times := before1750(), []float64{0, 1, 10, 100, 1000}
	for from, name := range names {
		found, exact := c.where(source(uint64(10+from)), from, atoms, times), c.exact(from, times)
		for i, year := range times {
			sum, total := 0.0, 0
			for p := range names {
				q := exact[i][p]
				sum += q
				total += found[i][p]
				if atoms*q < 100 {
					continue
				}
				compared++
				if math.Abs(float64(found[i][p])-atoms*q) > limit*math.Sqrt(atoms*q*(1-q))+1e-6 {
					t.Errorf("from %s after %g years: %d atoms in %s, want %g", name, year, found[i][p], names[p], atoms*q)
				}
			}
			if math.Abs(sum-1) > 1e-9 || total != atoms {
				t.Errorf("from %s after %g years: the shares add up to %g and the atoms to %d", name, year, sum, total)
			}
		}
		for p, q := range c.exact(from, []float64{20000})[0] {
			if want := c.pool[p] / c.total(); math.Abs(q-want) > 1e-6 {
				t.Errorf("from %s after 20,000 years: %g in %s, want %g", name, q, names[p], want)
			}
		}
	}
	t.Logf("%d of 125 counts compared", compared)
	if compared < 90 {
		t.Errorf("only %d counts are large enough", compared)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-years", "10000", "-atoms", "100", "-start", "soil", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"pools.csv": 7, "flows.csv": 10, "diary.csv": 32, "where.csv": 13, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		if again, _ := os.ReadFile(filepath.Join(dirs[1], name)); string(again) != string(data) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
	}
	for _, args := range [][]string{{"-years", "1"}, {"-start", "moon"}, {"-plants", "NaN"}, {"-atoms", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
