package main

import "testing"

func TestNext(t *testing.T) {
	cases := map[int]int{44: 93, 24: 57, 57: 24, 9: 8, 3: 0, 10: 10}
	for number, want := range cases {
		if got := next(number); got != want {
			t.Errorf("next(%d) = %d, want %d", number, got, want)
		}
	}
}
