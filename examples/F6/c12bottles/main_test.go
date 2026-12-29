package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// exact gives the chance that both variants are left, from the
// table of chances for each number of copies.
func exact(m int) float64 {
	p := make([]float64, m+1)
	p[m/2] = 1
	for range 19 {
		q := make([]float64, m+1)
		for k, pk := range p {
			x := float64(k) / float64(m)
			for j := range q {
				lg := func(n int) float64 { v, _ := math.Lgamma(float64(n + 1)); return v }
				c := math.Exp(lg(m) - lg(j) - lg(m-j))
				q[j] += pk * c * math.Pow(x, float64(j)) * math.Pow(1-x, float64(m-j))
			}
		}
		p = q
	}
	return 1 - p[0] - p[m]
}

func TestMixedAgainstExact(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 1))
	for _, m := range []int{32, 18} {
		sum := 0
		for range 200 {
			sum += mixed(m, rng)
		}
		got, want := float64(sum)/200, 107*exact(m)
		t.Logf("%d copies: exact %.2f of 107", m, want)
		if math.Abs(got-want) > 1 {
			t.Errorf("%d copies: got %.2f, want %.2f", m, got, want)
		}
	}
}
