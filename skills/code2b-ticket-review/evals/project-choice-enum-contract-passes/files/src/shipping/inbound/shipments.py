"""GET /v1/shipments/{id}: returns the carrier status value unchanged."""

from shipping.domain.shipment import Shipment


def build_shipment_body(shipment: Shipment) -> dict[str, str]:
    return {"id": shipment.shipment_id, "status": shipment.status.value}
