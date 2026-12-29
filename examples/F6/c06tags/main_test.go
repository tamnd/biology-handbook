package main

import "testing"

func TestKnownDistances(t *testing.T) {
	if got := distance(t, "CCAATC", "CGCATT"); got != 3 {
		t.Errorf("got %d; want 3", got)
	}
	if _, err := hammingDistance("ATG", "ATGG"); err == nil {
		t.Error("two lengths: want an error")
	}
}

// region codons
// allCodons gives the 64 words of three letters.
func allCodons() []string {
	const letters = "ACGT"
	var words []string
	for i := range 4 {
		for j := range 4 {
			for k := range 4 {
				words = append(words, letters[i:i+1]+
					letters[j:j+1]+letters[k:k+1])
			}
		}
	}
	return words
}

// endregion

// region distance
// distance ends the test when the function gives an error.
func distance(t *testing.T, x, y string) int {
	places, err := hammingDistance(x, y)
	if err != nil {
		t.Fatal(err)
	}
	return places
}

// endregion

// region rules
func TestDistanceRules(t *testing.T) {
	codons := allCodons()
	for _, x := range codons {
		for _, y := range codons {
			xy := distance(t, x, y)
			if (xy == 0) != (x == y) {
				t.Fatalf("%s and %s: distance %d", x, y, xy)
			}
			if xy != distance(t, y, x) {
				t.Fatalf("%s and %s: order matters", x, y)
			}
			for _, z := range codons {
				if distance(t, x, z) > xy+distance(t, y, z) {
					t.Fatalf("detour %s, %s, %s", x, y, z)
				}
			}
		}
	}
}

// endregion

func TestCodonCount(t *testing.T) {
	if n := len(allCodons()); n != 64 {
		t.Errorf("got %d codons; want 64", n)
	}
}

// Each read with one wrong letter is nearest to its own tag.
func TestOneWrongLetter(t *testing.T) {
	tags := []string{"AAGAGG", "CCAATC", "CGCATT", "ACCGAA"}
	reads := 0
	for _, own := range tags {
		for i := range len(own) {
			for _, letter := range []string{"A", "C", "G", "T"} {
				read := own[:i] + letter + own[i+1:]
				if read == own {
					continue
				}
				reads++
				for _, other := range tags {
					if other != own && distance(t, read, other) < 2 {
						t.Errorf("%s of %s is near %s", read, own, other)
					}
				}
			}
		}
	}
	if reads != 72 {
		t.Errorf("got %d reads; want 72", reads)
	}
}
