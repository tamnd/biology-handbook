// region test
package main

import "testing"

// The enzyme Taq I cuts DNA at TCGA: half of it is G or C.
func TestGCFraction(t *testing.T) {
	got, err := gcFraction("TCGA")
	if err != nil {
		t.Fatalf("gcFraction(TCGA) gives an error: %v", err)
	}
	if got != 0.5 {
		t.Errorf("gcFraction(TCGA) = %g; want 0.5", got)
	}
}

// endregion
