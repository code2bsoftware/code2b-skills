import unittest

from shipping.domain.shipment import Shipment, ShipmentStatus
from shipping.inbound.shipments import build_shipment_body


class ShipmentBodyTest(unittest.TestCase):
    def test_the_body_carries_the_carrier_status_value(self):
        body = build_shipment_body(Shipment("s-1", ShipmentStatus.IN_TRANSIT))
        self.assertEqual(body, {"id": "s-1", "status": "in_transit"})


if __name__ == "__main__":
    unittest.main()
