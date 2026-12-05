# Production AI Engineering Playbook

**Build AI systems that are reliable, testable and safe to operate.**

A practical, vendor-neutral field guide for backend engineers, AI platform engineers and architects. Learn the engineering patterns behind trustworthy agents rather than another collection of prompts.

## Start in five minutes

Requires Python 3.10+; no cloud account, API key or model download.

```bash
git clone https://github.com/shariquefaizi94-beep/shariquefaizi94-beep.git
cd shariquefaizi94-beep/production-ai-engineering-playbook
python engine.py
python -m unittest -v
```

The offline example allows a read, routes a write to review, and refuses an unknown tool. A model is intentionally replaced by an explicit proposal, so the policy boundary can be tested deterministically.

## Learning path

| Module | What you learn |
|---|---|
| [01 · Architecture](architecture.md) | Trust boundaries, retrieval, model proposals and tool execution |
| [02 · Evaluation](evaluation.md) | Test cases, metrics, release gates and failure drills |
| [03 · Reliability](reliability.md) | Retries, idempotency, cost limits and incident response |
| [04 · Runnable policy lab](engine.py) | Deterministic allow/review/deny decisions |
| [05 · Regression tests](test_engine.py) | Seven offline test cases covering normal and adverse paths |
| [06 · Agentic AI Engineering](agentic_ai/README.md) | Tool orchestration, independent approval, resource scope and 12 regression tests |
| [07 · Enterprise RAG](enterprise_rag/README.md) | Scoped retrieval, BM25, rank fusion, citations and 16 regression tests |

| [08 · Java AI Engineering](java_ai/README.md) | Java 21 gateway, Spring AI and Kafka architecture |
| [09 · AWS Generative AI](aws_genai/README.md) | Bedrock Converse adapter, model allowlist and guardrail configuration |
| [10 · LLMOps and Observability](llmops/README.md) | Metrics and release gates |
| [11 · AI System Design](system_design/README.md) | Capacity planning and three design case studies |

## Verification

Run all 54 Python unit tests with `python -m unittest -v`.
With JDK 21, run `java java_ai/PolicyGateway.java` for six additional checks.
All 60 checks passed locally for the v0.4 starter.

## Reference architecture

```mermaid
flowchart TD
 U[User request] --> A[Authenticate and authorize]
 A --> R[Scoped retrieval]
 R --> M[Model proposal]
 M --> P{Deterministic policy}
 P -->|Read allowed| T[Scoped tool]
 P -->|Write| H[Human review]
 P -->|Denied| D[Safe refusal]
 T --> O[Validated response]
 H --> O
 D --> O
 O --> E[Audit and evaluation]
```

## Design philosophy

- Treat model output as a proposal, never an authorization.
- Prefer deterministic checks for permissions, invariants and business rules.
- Measure outcomes with reproducible evaluation cases.
- Keep privileged operations behind scoped, audited tool boundaries.

## Scope and limitations

This is an educational v0.4 reference, not a production-ready agent runtime. The labs simulate identity and authorization; they do not implement real authentication, durable approval persistence or live LLM calls. Enterprise RAG implements offline lexical and character n-gram retrieval, not dense semantic vector search. Java AI is a standalone gateway, while Spring AI/Kafka are architecture blueprints. The Bedrock adapter is tested with a fake client; no live AWS request or deployment was performed. LLMOps metrics are offline. Evidence identifiers are illustrative; membership does not prove factual grounding. The original policy lab never executes a write; the agentic AI module demonstrates an approved write against a synthetic in-memory store.

## Contribute

Report a reproducible issue or propose an example with an expected result, test and explicit limitations. Avoid publishing credentials or customer data.

Maintained by [Sharique Faizi](../README.md) · Backend & Applied AI Engineer.
