package main

import "testing"

func TestF(t *testing.T) {
	for s, want := range map[string]int{
		"": 0, "C": 0, "CG": 1, "ATGCGC": 1, "GCGCAT": 1, "CGCG": 2,
	} {
		if got := f(s); got != want {
			t.Errorf("%q: got %d, want %d", s, got, want)
		}
	}
}
