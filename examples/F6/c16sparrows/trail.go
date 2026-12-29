package main

import (
	"crypto/sha256"
	"fmt"
	"os"
	"runtime"
)

// region trail
// writeTrail notes which Go and which file made the result.
func writeTrail(name, table string) error {
	data, err := os.ReadFile(table)
	if err != nil {
		return err
	}
	note := fmt.Sprintf("%s %s/%s\n%s\n%x\n", runtime.Version(),
		runtime.GOOS, runtime.GOARCH, table, sha256.Sum256(data))
	return os.WriteFile(name, []byte(note), 0o644)
}

// endregion
