# 03 · Reliability and operations

## Failure model

- Bound the deadline across retrieval, inference and each tool call; cancel work after the deadline.
- Retry only known transient failures, with capped exponential backoff and jitter.
- For writes, persist idempotency keys and reconcile uncertain outcomes before attempting another write.
- Use queues and bounded concurrency to absorb bursts. Isolate failures by dependency.
- Enforce token and tool-call budgets to prevent runaway loops.

## Telemetry

Track request success, policy decisions, tool failures, end-to-end p95/p99 latency, cost per completed task and review queue age. Correlate traces with a request ID; never log secret values or unredacted sensitive prompts.

## Operational drills

Simulate model outage, unavailable retrieval, malformed proposals, slow tools and duplicate deliveries. Verify the safe fallback, budget enforcement and audit trail. Define rollback triggers and a human-owned escalation process.

## Before launch

Validate tenant isolation, approval binding, data retention, threat modeling, load testing and incident drills. These controls are not implemented in the educational starter.
