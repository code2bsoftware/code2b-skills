package pricing

import "testing"

func TestCurrencyFormatter(t *testing.T) {
	if got := CurrencyFormatter(1250, "EUR"); got != "EUR 12.50" {
		t.Errorf("CurrencyFormatter(1250, \"EUR\") = %q, want %q", got, "EUR 12.50")
	}
	if got := CurrencyFormatter(-5, "USD"); got != "USD -0.05" {
		t.Errorf("CurrencyFormatter(-5, \"USD\") = %q, want %q", got, "USD -0.05")
	}
}
