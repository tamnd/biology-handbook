package main

import (
	"testing"
	"time"
)

func TestWeekday(t *testing.T) {
	// 2 September 2023 was a Saturday.
	if day, err := weekday("2023-09-02"); err != nil || day != time.Saturday {
		t.Error(day, err)
	}
	if _, err := weekday("2023-02-30"); err == nil {
		t.Error("30 February must give an error")
	}
}
