# LLMOps and AI Observability

Measure latency, successful task completion, token use and unauthorized action attempts without storing prompts. The offline module calculates nearest-rank p95 and evaluates illustrative release thresholds. Run `python -m unittest -v test_llmops`.

## Operational playbook
- Trace request ID, model version, retrieval version, tool outcome and latency; exclude raw secrets and sensitive prompts.
- Export aggregate metrics using OpenTelemetry and dashboards using Prometheus/Grafana; control label cardinality.
- Compare a candidate against a fixed held-out dataset; require enough observations and zero observed unauthorized actions for this example gate.
- Canary deployments need representative traffic, monitoring, rollback criteria and incident ownership. Zero observed failures does not prove zero risk.

[Back](../README.md). This is an offline metrics implementation, not a live telemetry exporter.
