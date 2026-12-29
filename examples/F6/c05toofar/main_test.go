package main

import (
	"strings"
	"testing"
)

func TestReadsTooFar(t *testing.T) {
	defer func() {
		err, ok := recover().(error)
		if !ok || !strings.Contains(err.Error(), "out of range [4] with length 4") {
			t.Errorf("got %v, want an index out of range", err)
		}
	}()
	main()
}
