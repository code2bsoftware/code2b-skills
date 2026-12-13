from engine.classify import classify_text
from engine.labels import Label


def test_invoice_text_is_an_invoice() -> None:
    assert classify_text("Invoice #12") is Label.INVOICE
