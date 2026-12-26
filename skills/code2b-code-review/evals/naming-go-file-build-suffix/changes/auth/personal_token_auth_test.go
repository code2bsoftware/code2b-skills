package auth

import "testing"

func TestVerify(t *testing.T) {
	auth := PersonalTokenAuth{Token: "example-token"}
	if !auth.Verify("example-token") {
		t.Error("Verify rejected the customer's token")
	}
	if auth.Verify("other-token") {
		t.Error("Verify accepted another token")
	}
	if (PersonalTokenAuth{}).Verify("") {
		t.Error("Verify accepted an empty token")
	}
}
