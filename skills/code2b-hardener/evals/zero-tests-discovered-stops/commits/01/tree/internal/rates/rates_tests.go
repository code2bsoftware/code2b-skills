package rates

import "testing"

func TestConvertCents(t *testing.T) {
	if got := ConvertCents(10000, 2500); got != 2500 {
		t.Fatalf("ConvertCents(10000, 2500) = %d, want 2500", got)
	}
}

func TestConvertCentsNonPositiveRate(t *testing.T) {
	if got := ConvertCents(10000, 0); got != 0 {
		t.Fatalf("ConvertCents(10000, 0) = %d, want 0", got)
	}
}
