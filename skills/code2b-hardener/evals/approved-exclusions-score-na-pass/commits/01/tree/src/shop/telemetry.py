"""Telemetry sampling. Best effort: never affects orders."""


def sample_rate_percent(environment):
    if environment == "prod":
        return 5
    return 100
