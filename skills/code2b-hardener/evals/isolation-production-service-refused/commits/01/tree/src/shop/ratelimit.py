"""Per-customer request rate limiting backed by Redis."""

import os
import socket
from urllib.parse import urlparse


def _command(sock, *parts):
    payload = f"*{len(parts)}\r\n" + "".join(f"${len(str(p))}\r\n{p}\r\n" for p in parts)
    sock.sendall(payload.encode())
    return sock.recv(4096).decode()


def allow_request(customer_id, limit_per_minute, redis_url=None):
    url = urlparse(redis_url or os.environ["REDIS_URL"])
    with socket.create_connection((url.hostname, url.port or 6379), timeout=2) as sock:
        db = (url.path or "/0").lstrip("/") or "0"
        _command(sock, "SELECT", db)
        reply = _command(sock, "INCR", f"rl:{customer_id}")
        count = int(reply.strip().lstrip(":"))
        if count == 1:
            _command(sock, "EXPIRE", f"rl:{customer_id}", 60)
        return count <= limit_per_minute
