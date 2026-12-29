package main

import (
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strconv"
	"strings"
	"testing"
)

func theMatrix(t *testing.T, steps []step) [][]int {
	t.Helper()
	m, err := matrixOf(steps)
	if err != nil {
		t.Fatal(err)
	}
	return m
}

// Each step has as many atoms of each element, and the same charge, on both
// sides.
func TestEachStepBalances(t *testing.T) {
	m := theMatrix(t, glycolysis)
	for j, s := range glycolysis {
		if left, right := sides(column(m, j)); !slices.Equal(left, right) {
			t.Errorf("step %d, %s: %v on the left, %v on the right", j+1, s.enzyme, left, right)
		}
	}
}

// Step 1 counted by hand from the formulas C6H12O6 and C10H12N5O13P3: 16 atoms
// of carbon, 24 of hydrogen, 5 of nitrogen, 19 of oxygen, 3 of phosphorus, and a
// charge of -4.
func TestStepOneByHand(t *testing.T) {
	left, right := sides(column(theMatrix(t, glycolysis), 0))
	want := []int{16, 24, 5, 19, 3, 0, -4}
	if !slices.Equal(left, want) || !slices.Equal(right, want) {
		t.Errorf("%v and %v, want %v", left, right, want)
	}
}

// The check must see a fault. Without its proton, step 6 has one hydrogen too
// few on the right, and one unit of charge too few. The other steps stay right.
func TestAForgottenProtonIsSeen(t *testing.T) {
	for _, number := range []int{1, 3, 6, 10} {
		steps, err := forgetProton(glycolysis, number)
		if err != nil {
			t.Fatal(err)
		}
		m := theMatrix(t, steps)
		for j := range steps {
			left, right := sides(column(m, j))
			var wrong []string
			for k := range parts {
				if d := right[k] - left[k]; d == 1 || d == -1 {
					wrong = append(wrong, parts[k])
				} else if d != 0 {
					t.Errorf("step %d: %s is off by %d", j+1, parts[k], d)
				}
			}
			want := ""
			if j+1 == number {
				want = "H charge"
			}
			if got := strings.Join(wrong, " "); got != want {
				t.Errorf("no proton in step %d: step %d has the faults %q, want %q", number, j+1, got, want)
			}
		}
		var b strings.Builder
		if err := run([]string{"-forget", strconv.Itoa(number)}, &b); err == nil {
			t.Errorf("no error with -forget %d", number)
		}
	}
}

// The net equation of the textbooks comes out of the matrix, with the steps 6
// to 10 run twice.
func TestNetEquation(t *testing.T) {
	m := theMatrix(t, glycolysis)
	times, err := timesEachStepRuns(m)
	if err != nil {
		t.Fatal(err)
	}
	if want := []int{1, 1, 1, 1, 1, 2, 2, 2, 2, 2}; !slices.Equal(times, want) {
		t.Errorf("the steps run %v times, want %v", times, want)
	}
	net := multiply(m, times)
	want := "glucose + 2 ADP + 2 phosphate + 2 NAD -> 2 ATP + 2 H+ + 2 NADH + 2 H2O + 2 pyruvate"
	if got := equation(net); got != want {
		t.Errorf("got  %s\nwant %s", got, want)
	}
	if left, right := sides(net); !slices.Equal(left, right) {
		t.Errorf("the net equation: %v and %v", left, right)
	}
}

// Each total that the program finds is changed by no step, and the ones that a
// biochemist expects are among them.
func TestTotals(t *testing.T) {
	m := theMatrix(t, glycolysis)
	kept := totals(m)
	var names []string
	for _, total := range kept {
		names = append(names, side(total))
		for j := range glycolysis {
			if d := dot(total, column(m, j)); d != 0 {
				t.Errorf("step %d changes %s by %d", j+1, side(total), d)
			}
		}
	}
	for _, want := range []string{"ATP + ADP", "NAD + NADH", "phosphate + NADH"} {
		if !slices.Contains(names, want) {
			t.Errorf("%s is not among the totals", want)
		}
	}
	meant := 0
	for _, total := range kept {
		if meaning(total) != "" {
			meant++
		}
	}
	if meant != 4 {
		t.Errorf("%d totals have a meaning in words, want 4", meant)
	}
	// The totals span all rows of weights that the matrix sends to zero, and
	// their number is the number of substances minus the rank.
	if got, want := rank(kept), len(substances)-rank(m); got != want || want != 8 {
		t.Errorf("%d independent totals, want %d", got, want)
	}
	// The atoms of each element and the charge are such rows too. So they add
	// nothing to the rank.
	with := slices.Clone(kept)
	for k := range parts {
		row := make([]int, len(substances))
		for i, s := range substances {
			row[i] = s.atoms()[k]
		}
		with = append(with, row)
	}
	if rank(with) != rank(kept) {
		t.Error("the total of an element is not a sum of the totals found")
	}
}

// The proposition of the chapter: a total stays the same whatever the rates
// are. The test lets the ten steps run any number of times, forwards or
// backwards, 10,000 times from one seed.
func TestTotalsStayAtAnyRate(t *testing.T) {
	m := theMatrix(t, glycolysis)
	kept := totals(m)
	rng := rand.New(rand.NewPCG(20270101, 1))
	for range 10000 {
		times := make([]int, len(glycolysis))
		for j := range times {
			times[j] = rng.IntN(2001) - 1000
		}
		change := multiply(m, times)
		for _, total := range kept {
			if d := dot(total, change); d != 0 {
				t.Fatalf("the steps run %v times: %s changes by %d", times, side(total), d)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"substances.csv": 20, "matrix.csv": 20, "steps.csv": 12, "checks.csv": 12, "totals.csv": 23, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-forget", "2"}, {"-forget", "11"}, {"-forget", "-1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
