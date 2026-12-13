"""Shipment model. Status values come from the carrier API v1 contract (ADR 0001)."""

from dataclasses import dataclass
from enum import StrEnum


class ShipmentStatus(StrEnum):
    PENDING = "pending"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"


@dataclass(frozen=True, slots=True)
class Shipment:
    shipment_id: str
    status: ShipmentStatus
