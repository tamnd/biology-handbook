package main

import "testing"

func TestFirstLoss(t *testing.T) {
	cases := []struct {
		grams []float64
		want  int
	}{
		{[]float64{2, 5, 9, 8}, 3},
		{[]float64{3, 3, 4}, -1},
		{[]float64{5, 4, 6, 2}, 1},
		{[]float64{7}, -1},
		{[]float64{}, -1},
	}
	for _, c := range cases {
		if got := f(c.grams); got != c.want {
			t.Errorf("%v: got %d; want %d", c.grams, got, c.want)
		}
	}
}
