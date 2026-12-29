package main

import "testing"

func TestShared(t *testing.T) {
	a := []string{"daisy", "clover", "nettle", "dandelion"}
	b := []string{"clover", "plantain", "daisy"}
	if f(a, b) != 2 || countShared(a, b) != 2 {
		t.Errorf("f %d, countShared %d; want 2, 2", f(a, b), countShared(a, b))
	}
	if countShared(nil, b) != 0 || f(nil, b) != 0 {
		t.Error("an empty list shares nothing")
	}
}
