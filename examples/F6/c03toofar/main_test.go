package main

import "testing"

// The seventh round reads a letter that is not there, and the program stops.
func TestStopsPastTheEnd(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Error("the program came to its end; want a stop at index 6")
		}
	}()
	main()
}
