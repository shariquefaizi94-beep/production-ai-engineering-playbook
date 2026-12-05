# AI System Design

Three architecture case studies with trade-offs and capacity planning. Run `python -m unittest -v test_system_design`.

| Case | Architecture | Key decision |
|---|---|---|
| Enterprise knowledge assistant | ACL-filtered retrieval, model adapter, citation checks | Favor evidence and abstention over unsupported answers |
| IT incident agent | Event queue, bounded workflow, deterministic policy, review | Separate model proposal from write authorization |
| AI API platform | Gateway, routing, quotas, model adapters, telemetry | Isolate tenants and enforce budgets before invoking models |

## Capacity exercise
At 10 average requests/sec, 2 seconds mean service time and a peak factor of 3, estimate 60 simultaneous in-flight requests at peak, assuming peak latency stays constant. At 1,000 tokens/request and a hypothetical blended price of $2 per million tokens, daily token cost is $1,728. This is an illustrative workload, not a provider quote; storage, retrieval, retries, caching and other costs are excluded.

## Design review rubric
Specify requirements and SLOs, data flow and trust boundaries, scale assumptions, failure modes, cost, authorization and evaluation. Explain alternative designs and what evidence would change the decision. Validate through load tests and failure drills rather than treating estimates as measured performance.

[Back](../README.md)
