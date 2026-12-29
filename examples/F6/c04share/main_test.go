package main

import "testing"

func Example() {
	main()
	// Output:
	// 0.83
	// no answer: letter 'N' at place 7 is not A, C, G or T
	// no answer: the sequence is empty
}

func TestGCFraction(t *testing.T) {
	cases := []struct {
		s    string
		want float64
		ok   bool
	}{
		{"GC", 1, true},
		{"AT", 0, true},
		{"ACGT", 0.5, true},
		{"", 0, false},
		{"acgt", 0, false},
		{"ACGU", 0, false},
	}
	for _, c := range cases {
		got, err := gcFraction(c.s)
		if (err == nil) != c.ok || got != c.want {
			t.Errorf("%q: %v, %v", c.s, got, err)
		}
	}
}
