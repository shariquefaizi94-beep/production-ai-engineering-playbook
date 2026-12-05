"""Illustrative capacity and cost estimates; not cloud price quotes."""
from math import ceil, isfinite
def estimate(rps, mean_seconds, peak_factor, tokens_per_request, price_per_million):
    vals = (rps, mean_seconds, peak_factor, tokens_per_request, price_per_million)
    if any(not isfinite(x) or x < 0 for x in vals) or peak_factor < 1:
        raise ValueError("invalid assumptions")
    daily = rps * 86400
    return {"daily_requests": daily, "peak_concurrency": ceil(rps*peak_factor*mean_seconds),
            "daily_tokens": daily*tokens_per_request,
            "daily_cost": daily*tokens_per_request*price_per_million/1_000_000}
