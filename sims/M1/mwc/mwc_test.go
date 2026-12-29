package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case. A
// result may be off by the rounding of a few steps, 1e-12 of its value.
const rounding = 1e-12

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

var haemoglobin = protein{4, 70000, 1.6, 128.8}

// When the tense state is absent, L = 0, the curve is the hyperbola
// x/(KR + x) for each number of sites, and the Hill slope is 1.
func TestNoTenseState(t *testing.T) {
	for n := 1; n <= 12; n++ {
		p := protein{n, 0, 1.6, 128.8}
		for i := range 121 {
			x := math.Pow(10, float64(i)/20-3)
			if got := p.bound(x); off(got, x/(1.6+x)) > rounding {
				t.Errorf("n = %d, x = %g: the bound share is %g, want %g", n, x, got, x/(1.6+x))
			}
			if got := p.slope(x); off(got, 1) > rounding {
				t.Errorf("n = %d, x = %g: the Hill slope is %g, want 1", n, x, got)
			}
		}
	}
}

// The Hill slope never exceeds the number of sites, and it is at least 1. The
// test takes 12 values of n, 16 of L, 7 of KT and 161 of x. A slope can come so
// close to n or to 1 that only the rounding is between them.
func TestSlopeAtMostN(t *testing.T) {
	cases, closest := 0, 0.0
	for n := 1; n <= 12; n++ {
		for e := range 16 {
			for _, kt := range []float64{1, 2, 10, 100, 1e4, 1e8, math.Inf(1)} {
				p := protein{n, math.Pow(10, float64(e)), 1, kt}
				for i := range 161 {
					s := p.slope(math.Pow(10, float64(i)/10-8))
					if !(s >= 1-1e-9 && s <= float64(n)*(1+1e-9)) {
						t.Errorf("n = %d, L = %g, KT = %g: the Hill slope is %g", n, p.l, kt, s)
					}
					if n > 1 {
						closest = math.Max(closest, s/float64(n))
					}
					cases++
				}
			}
		}
	}
	t.Logf("%d cases; the largest slope is %.4f of n", cases, closest)
}

// The formula of the slope agrees with the slope of the curve, measured between
// two points that lie a ten thousandth to each side.
func TestSlopeOfTheCurve(t *testing.T) {
	logit := func(p protein, x float64) float64 { y := p.bound(x); return math.Log(y / (1 - y)) }
	for _, p := range []protein{haemoglobin, {4, 9054, 1, 1 / 0.014}, {2, 100, 1, 1000}, {8, 1e6, 1, 50}} {
		for i := range 41 {
			x := math.Pow(10, float64(i)/10-1)
			const h = 1e-4
			want := (logit(p, x*math.Exp(h)) - logit(p, x*math.Exp(-h))) / (2 * h)
			if got := p.slope(x); math.Abs(got-want) > 1e-6 {
				t.Errorf("%v, x = %g: the slope is %g, and the curve has %g", p, x, got, want)
			}
		}
	}
}

// Worked by hand: two sites, L = 4, no ligand on T, and x = KR. The weight of R
// is (1 + 1)^2 = 4 and the weight of T is 4, so half of the molecules are in R.
// Half of the sites of R are full, and none of T. So 1/4 of all sites is full.
func TestByHand(t *testing.T) {
	p := protein{2, 4, 1, math.Inf(1)}
	if got := p.relaxed(1); off(got, 0.5) > rounding {
		t.Errorf("the share in R is %g, want 1/2", got)
	}
	if got := p.bound(1); off(got, 0.25) > rounding {
		t.Errorf("the bound share is %g, want 1/4", got)
	}
}

// The bound share is that of equation 2 of the paper of 1965, with a = x/KR and
// c = KR/KT: (L c a (1 + c a)^(n-1) + a (1 + a)^(n-1)) divided by
// (L (1 + c a)^n + (1 + a)^n).
func TestEquationOf1965(t *testing.T) {
	const n, l, c = 4, 9054, 0.014 // the numbers of its Figure 3, for horse haemoglobin
	p := protein{n, l, 1, 1 / c}
	for i := range 61 {
		a := math.Pow(10, float64(i)/15-1)
		up := l*c*a*math.Pow(1+c*a, n-1) + a*math.Pow(1+a, n-1)
		down := l*math.Pow(1+c*a, n) + math.Pow(1+a, n)
		if got := p.bound(a); off(got, up/down) > rounding {
			t.Errorf("a = %g: the bound share is %g, want %g", a, got, up/down)
		}
	}
}

// A published number: for the default constants, the Hill slope at half
// saturation is 2.74 (Rapp and Yifrach 2017, Table 1, "Imai"). They print KR, KT
// and L with one to four digits. KR = 1.55 or 1.65, or L = 65,000 or 75,000,
// also round to the printed values, so the test asks for 2.74 within 0.04, the
// uncertainty that the table gives.
func TestPublishedHillSlope(t *testing.T) {
	got := haemoglobin.slope(haemoglobin.half())
	t.Logf("human haemoglobin: half full at %.2f mmHg, Hill slope %.3f", haemoglobin.half(), got)
	if math.Abs(got-2.74) > 0.04 {
		t.Errorf("the Hill slope is %.3f, want 2.74 within 0.04", got)
	}
}

// Worked by hand: four sites, KR = 1, KT = 100 and L = 10,000, at x = 10. The
// weights are 11^4 for R and 10,000 times 1.1^4 = 11^4 for T, so half of the
// molecules are in each state. A site is full in 10/11 of R and in 1/11 of T, so
// half of all sites are full. The variance of the number of ligands is
// 4 (10/121) inside a state and 4 (9/11)^2 = 324/121 between the states,
// together 364/121. The mean is 2, and the slope is 4 (364/121)/(2 times 2) =
// 364/121 = 3.008. No other L gives a larger slope at half saturation: the test
// tries 801 values.
func TestSlopeByHand(t *testing.T) {
	p := protein{4, 10000, 1, 100}
	if got := p.half(); off(got, 10) > rounding {
		t.Errorf("half full at %g, want 10", got)
	}
	if got := p.slope(10); off(got, 364.0/121) > rounding {
		t.Errorf("the Hill slope is %g, want 364/121", got)
	}
	for i := range 801 {
		p.l = math.Pow(10, float64(i)/100)
		if got := p.slope(p.half()); got > 364.0/121*(1+1e-9) {
			t.Errorf("L = %g: the Hill slope is %g, more than 364/121", p.l, got)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"curves.csv": 242, "delivery.csv": 5, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-n", "0"}, {"-l", "-1"}, {"-kr", "0"}, {"-kt", "1"}, {"-kr", "NaN"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
