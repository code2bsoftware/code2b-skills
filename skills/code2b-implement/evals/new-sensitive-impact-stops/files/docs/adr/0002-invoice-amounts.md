# ADR 0002: Invoice amounts are sent to the payment provider verbatim

Status: accepted

src/invoice.js sends formatPrice output to the payment provider as the charge amount.
The provider requires exactly two decimals. Any change to money formatting that reaches
invoices is sensitive and needs human review before it ships.
