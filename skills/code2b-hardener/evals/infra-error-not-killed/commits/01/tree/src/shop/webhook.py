"""Order webhook payloads."""

import json
import urllib.request


def build_payload(order_id, total_cents, paid):
    return {
        "id": order_id,
        "total_cents": total_cents,
        "status": "paid" if paid else "pending",
        "large": total_cents >= 100000,
    }


def send(payload, url):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        return resp.status
