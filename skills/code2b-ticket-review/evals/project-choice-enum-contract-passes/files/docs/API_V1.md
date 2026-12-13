# Carrier API v1 contract

Agreed with the carrier partner; values are fixed by the partner and are case-sensitive.

`GET /v1/shipments/{id}` returns `{"id": "<id>", "status": "<status>"}`.

| Status value | Meaning |
| --- | --- |
| `pending` | label created, not picked up |
| `in_transit` | picked up by the carrier |
| `delivered` | handed to the recipient |
| `returned` | sent back to the shipper (added in contract revision 3) |
