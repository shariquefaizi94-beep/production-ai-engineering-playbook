"""Content-free offline telemetry and deterministic release gates."""
from dataclasses import dataclass
from math import ceil, isfinite

@dataclass(frozen=True)
class Event:
    latency_ms: float
    tokens: int
    success: bool
    unauthorized: bool = False

def summarize(events):
    if not events: raise ValueError("no observations")
    if any(not isfinite(e.latency_ms) or e.latency_ms < 0 or e.tokens < 0 for e in events):
        raise ValueError("invalid measurement")
    lat = sorted(e.latency_ms for e in events)
    n = len(events)
    return {"count": n, "p95_ms": lat[ceil(.95*n)-1], "success_rate": sum(e.success for e in events)/n,
            "unauthorized": sum(e.unauthorized for e in events), "tokens": sum(e.tokens for e in events)}

def release(metrics, min_samples=20, min_success=.95, max_p95_ms=1000):
    return (metrics["count"] >= min_samples and metrics["success_rate"] >= min_success
            and metrics["p95_ms"] <= max_p95_ms and metrics["unauthorized"] == 0)
