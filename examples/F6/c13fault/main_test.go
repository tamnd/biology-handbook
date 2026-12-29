package main

import (
	"slices"
	"testing"
)

// The fault: when one word is left, the loop ends without a look.
func TestFaultMissesWords(t *testing.T) {
	list := []string{"AC", "CA", "CC", "GT", "TA", "TG", "TT"}
	var missed []string
	for _, word := range list {
		if !isInList(list, word) {
			missed = append(missed, word)
		}
	}
	if !slices.Equal(missed, []string{"AC", "CC", "TA", "TT"}) {
		t.Errorf("missed %v", missed)
	}
}
