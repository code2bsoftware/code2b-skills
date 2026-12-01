"""Telemetry export batching."""


def batch_size(queue_length):
    if queue_length > 500:
        return 100
    return 20
