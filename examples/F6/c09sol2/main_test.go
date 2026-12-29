package main

import "testing"

func TestSignOfScore20(t *testing.T) {
	if got := int('5') - 33; got != 20 {
		t.Errorf("score %d, want 20", got)
	}
}
