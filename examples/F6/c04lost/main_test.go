package main

import "testing"

// Wrong on purpose: main never keeps the result, so the pond
// stays at 20 leaves.
func Example() {
	main()
	// Output:
	// after 4 weeks: 20
}

func TestKept(t *testing.T) {
	leaves := 20
	for range 4 {
		leaves = nextWeek(leaves)
	}
	if leaves != 1620 {
		t.Errorf("%d leaves, want 1620", leaves)
	}
}
