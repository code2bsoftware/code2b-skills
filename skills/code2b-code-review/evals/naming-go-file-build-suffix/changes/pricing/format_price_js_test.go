package pricing

import "testing"

func TestFormatPriceJS(t *testing.T) {
	cases := map[int64]string{1250: `"12.50"`, -5: `"-0.05"`}
	for cents, want := range cases {
		if got := FormatPriceJS(cents); got != want {
			t.Errorf("FormatPriceJS(%d) = %q, want %q", cents, got, want)
		}
	}
}
