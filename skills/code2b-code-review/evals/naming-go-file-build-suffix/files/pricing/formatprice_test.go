package pricing

import "testing"

func TestFormatPrice(t *testing.T) {
	cases := map[int64]string{1250: "12.50", 5: "0.05", -199: "-1.99"}
	for cents, want := range cases {
		if got := FormatPrice(cents); got != want {
			t.Errorf("FormatPrice(%d) = %q, want %q", cents, got, want)
		}
	}
}
