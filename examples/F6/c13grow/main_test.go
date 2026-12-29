package main

import "testing"

func TestCompared(t *testing.T) {
	if n := compared("GATTACAGAT", "ACC"); n != 12 {
		t.Errorf("%d; want 12", n)
	}
	if n := looks([]string{"A", "B", "C", "D", "E", "F", "G"}, "CC"); n != 3 {
		t.Errorf("%d; want 3", n)
	}
}
