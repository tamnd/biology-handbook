package main

import "testing"

func TestCountWords(t *testing.T) {
	words, once := countWords("GATTACAGAT", 2) // GA AT TT TA AC CA AG GA AT
	if words != 7 || once != 5 {
		t.Errorf("%d words, %d once; want 7, 5", words, once)
	}
}
