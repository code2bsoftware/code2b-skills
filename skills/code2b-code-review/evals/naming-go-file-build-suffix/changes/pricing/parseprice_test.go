package pricing

import "testing"

func TestParsePrice(t *testing.T) {
	cases := map[string]int64{"12.50": 1250, "0.05": 5, "0.00": 0}
	for text, want := range cases {
		got, err := ParsePrice(text)
		if err != nil || got != want {
			t.Errorf("ParsePrice(%q) = %d, %v, want %d, nil", text, got, err, want)
		}
	}
	for _, text := range []string{"", "12", "12.5", "12.505", "-1.00", "a.bc"} {
		if _, err := ParsePrice(text); err == nil {
			t.Errorf("ParsePrice(%q) returned no error", text)
		}
	}
}
