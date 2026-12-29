package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case.

// The check of the plan: with the golden angle, the numbers of a seed and of its
// nearest neighbour differ by a Fibonacci number. The test looks at each seed
// from the third on, in a head of 5,000, and at the second set of spirals too.
func TestGoldenAngleGivesFibonacciNumbers(t *testing.T) {
	seeds := head(golden, 5000)
	found := map[int]int{}
	for n := 3; n <= len(seeds); n++ {
		first, second := neighbours(seeds, n)
		found[first.difference]++
		if !isFibonacci(first.difference) || !isFibonacci(second.difference) {
			t.Errorf("seed %d: the nearest neighbours differ by %d and %d", n, first.difference, second.difference)
		}
	}
	t.Logf("the differences of nearest neighbours, with the number of seeds: %v", found)
}

// The test above would say nothing if each angle gave Fibonacci numbers. With
// these four angles no nearest neighbour in the outer half has one.
func TestOtherAnglesGiveOtherNumbers(t *testing.T) {
	for _, s := range []string{"138", "100", "2/7", "99.5"} {
		a, err := parse(s)
		if err != nil {
			t.Fatal(err)
		}
		other := 0
		seeds := head(a, 1000)
		for n := 501; n <= 1000; n++ {
			if first, _ := neighbours(seeds, n); !isFibonacci(first.difference) {
				other++
			}
		}
		t.Logf("%s: %d of 500 seeds have a difference that is no Fibonacci number", s, other)
		if other < 500 {
			t.Errorf("%s: only %d of 500 seeds have a difference that is no Fibonacci number", s, other)
		}
	}
}

// The search of neighbours stops early. The test compares it with a search of
// all pairs, for four angles and each seed.
func TestNeighboursAgainstAllPairs(t *testing.T) {
	for _, s := range []string{"golden", "137.5", "2/5", "61.3"} {
		a, _ := parse(s)
		seeds := head(a, 400)
		for n := 1; n <= 400; n++ {
			best := math.Inf(1)
			for j, other := range seeds {
				if j != n-1 {
					best = min(best, distance(seeds[n-1], other))
				}
			}
			if first, second := neighbours(seeds, n); first.distance != best || second.distance < best || first.difference == second.difference {
				t.Fatalf("%s, seed %d: %v and %v, and the nearest seed is %g away", s, n, first, second, best)
			}
		}
	}
}

// For p/q of a turn in lowest terms there are q straight rows: the seeds stand
// in q directions, and seed n + q stands behind seed n and no seed between them
// does. The test takes each such fraction with q from 2 to 40. For the simple
// ones, q up to 8, the nearest neighbour in the outer half is in the same row.
func TestPartsOfATurnGiveStraightRows(t *testing.T) {
	fractions := 0
	for q := int64(2); q <= 40; q++ {
		for p := int64(1); p < q; p++ {
			a := lowest(p, q)
			if a.q != q {
				continue // not in lowest terms
			}
			fractions++
			directions := map[float64]bool{}
			for n := 1; n <= 200; n++ {
				directions[a.part(n)] = true
				for m := 1; m <= int(q); m++ {
					if same := a.part(n) == a.part(n+m); same != (m == int(q)) {
						t.Fatalf("%v: seeds %d and %d in one row: %v", a, n, n+m, same)
					}
				}
			}
			if len(directions) != int(q) {
				t.Errorf("%v: %d rows, want %d", a, len(directions), q)
			}
			if q > 8 {
				continue
			}
			seeds := head(a, 1000)
			for n := 501; n <= 1000; n++ {
				if first, _ := neighbours(seeds, n); first.difference != int(q) {
					t.Fatalf("%v: seed %d and its nearest neighbour differ by %d", a, n, first.difference)
				}
			}
		}
	}
	t.Logf("%d fractions", fractions)
}

// Worked by hand: 137.5 degrees are 1375/3600 = 55/144 of a turn, and 90 degrees
// a quarter. With a quarter of a turn, seed 100 is 10 from the centre, and seed
// 96 behind it at sqrt 96 = 9.798. The two are 0.202 apart.
func TestByHand(t *testing.T) {
	for s, want := range map[string]angle{"137.5": {55, 144}, "90": {1, 4}, "2/5": {2, 5}, "144": {2, 5}, "4/10": {2, 5}} {
		if a, err := parse(s); err != nil || a != want {
			t.Errorf("%s is %v (%v), want %v", s, a, err, want)
		}
	}
	first, _ := neighbours(head(angle{1, 4}, 100), 100)
	if first.difference != 4 || math.Abs(first.distance-(10-math.Sqrt(96))) > 1e-12 {
		t.Errorf("the nearest neighbour of seed 100 is %v", first)
	}
	if got := golden.degrees(); math.Abs(got-137.50776) > 1e-5 {
		t.Errorf("the golden angle is %g degrees", got)
	}
}

// The square root gives each seed the same area: a circle of radius r holds r*r
// seeds, within one. In the golden head the seeds 1 and 4 are the closest pair,
// at 1.602, worked by hand from the law of cosines: the angle between them is 3
// golden angles less a turn, 52.52 degrees, and 1 + 4 - 4 cos 52.52 = 2.566 is
// the square of 1.602. No pair further out is closer, up to 5,000 seeds.
func TestRoomForEachSeed(t *testing.T) {
	seeds := head(golden, 5000)
	for r := 1.0; r <= 70; r++ {
		n := 0
		for _, s := range seeds {
			if math.Hypot(s.x, s.y) <= r+1e-9 {
				n++
			}
		}
		if math.Abs(float64(n)-r*r) > 1 {
			t.Errorf("%d seeds within %g, want %g", n, r, r*r)
		}
	}
	for _, n := range []int{100, 500, 2000, 5000} {
		d := closest(head(golden, n))
		t.Logf("%d seeds: the closest two are %.4f apart", n, d)
		if math.Abs(d-math.Sqrt(5-4*math.Cos(3*2*math.Pi*goldenTurn))) > 1e-9 {
			t.Errorf("%d seeds: the closest two are %g apart", n, d)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"seeds.csv": 502, "compare.csv": 2502, "angles.csv": 723, "spirals.csv": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		kept, err := os.ReadFile(filepath.Join("out", name))
		if err != nil || string(kept) != string(data) {
			t.Errorf("out/%s is not the output of the program (%v)", name, err)
		}
	}
	for _, args := range [][]string{{"-angle", "0"}, {"-angle", "360"}, {"-angle", "5/2"}, {"-angle", "1/0"}, {"-angle", "NaN"}, {"-angle", "1e9"}, {"-seeds", "3"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
