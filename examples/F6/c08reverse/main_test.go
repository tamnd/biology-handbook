package main

import "testing"

func TestKnownAnswer(t *testing.T) {
	got, err := reverseComplement("ATGCA")
	if got != "TGCAT" || err != nil {
		t.Errorf("got %q, %v, want TGCAT", got, err)
	}
}

func TestTwiceGivesTheStart(t *testing.T) {
	// region rule
	for _, dna := range []string{"", "A", "ATGCA", "GGGCGGCG"} {
		once, _ := reverseComplement(dna)
		twice, _ := reverseComplement(once)
		if twice != dna {
			t.Errorf("%q came back as %q", dna, twice)
		}
	}
	// endregion
}

func TestStrangeLetter(t *testing.T) {
	if got, err := reverseComplement("ATN"); err == nil || got != "" {
		t.Errorf("got %q, %v", got, err)
	}
}
