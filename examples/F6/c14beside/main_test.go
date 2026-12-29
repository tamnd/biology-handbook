package main

import "testing"

func TestSmallFacts(t *testing.T) {
	seven := 7
	if seven/2 != 3 || -seven/2 != -3 {
		t.Errorf("7/2 = %d and -7/2 = %d", seven/2, -seven/2)
	}
	birds := map[string]int{"Adelie": 151}
	if birds["Gentoo"] != 0 {
		t.Errorf("a name that is not there gives %d", birds["Gentoo"])
	}
}
