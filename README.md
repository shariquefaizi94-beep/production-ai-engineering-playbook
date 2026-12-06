<div align="center">

# 📘 Production AI Engineering Playbook

### Build AI systems that are reliable, testable and safe to operate.

A free, vendor-neutral field guide for **backend engineers, AI platform engineers and architects**. Learn the engineering patterns behind trustworthy AI agents (trust boundaries, evals, approvals, RAG, LLMOps, system design) with **runnable labs and 60 offline checks**, not another collection of prompts.

[![CI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/actions/workflows/ci.yml)
[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/production-ai-engineering-playbook?style=social)](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/stargazers)
[![Release](https://img.shields.io/github/v/release/shariquefaizi94-beep/production-ai-engineering-playbook?logo=github)](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/releases/latest)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-21-ED8B00?logo=openjdk&logoColor=white)
![Checks](https://img.shields.io/badge/checks-60_offline-2EA44F)
![No API key](https://img.shields.io/badge/API_key-not_needed-159579)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-159579)](CONTRIBUTING.md)

[Start in five minutes](#start-in-five-minutes) · [Learning path](#learning-path) · [Paths by role](#pick-a-path-for-your-role) · [Reference architecture](#reference-architecture) · [Contribute](CONTRIBUTING.md)

</div>

<br>

> [!TIP]
> Learning to ship AI agents to production? **[Star this repo](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/stargazers)** to keep it handy. New modules and labs land here first.

## Why this playbook?

Most AI tutorials stop at "the demo works". Production systems fail somewhere else: an agent writes to the wrong tenant, an approval is replayed, a retrieved document smuggles in instructions, a model upgrade quietly breaks a workflow, or costs run away. These are **engineering** problems with engineering solutions.

This playbook teaches those solutions with code you can run on a laptop in minutes. Every lab replaces the model with an explicit, deterministic proposal, so the safety boundary itself can be tested.

## Start in five minutes

Run every offline check (Python and Java) without installing anything:

```bash
docker run --rm ghcr.io/shariquefaizi94-beep/production-ai-engineering-playbook
```

Requires Python 3.10+. No cloud account, API key or model download.

```bash
git clone https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook.git
cd production-ai-engineering-playbook
python engine.py           # allow a read, route a write to review, refuse an unknown tool
python -m unittest -v      # 54 offline tests
java java_ai/PolicyGateway.java   # optional, JDK 21: 6 more checks
```

## Learning path

| # | Module | What you learn | Runnable |
|---|---|---|---|
| 01 | [Architecture and trust boundaries](architecture.md) | Trust boundaries, scoped retrieval, model proposals and tool execution | concepts + exercise |
| 02 | [Evaluation](evaluation.md) | Test cases, metrics, release gates and failure drills | concepts + exercise |
| 03 | [Reliability](reliability.md) | Retries, idempotency, cost limits and incident response | concepts + exercise |
| 04 | [Runnable policy lab](engine.py) | Deterministic allow / review / deny decisions | `python engine.py` |
| 05 | [Regression tests](test_engine.py) | Normal and adverse paths for the policy lab | 7 tests |
| 06 | [Agentic AI engineering](agentic_ai/README.md) | Tool orchestration, independent approval, resource scope | 12 tests |
| 07 | [Enterprise RAG](enterprise_rag/README.md) | Scoped retrieval, BM25, rank fusion and citations | 16 tests |
| 08 | [Java AI engineering](java_ai/README.md) | Java 21 policy gateway, Spring AI and Kafka architecture | 6 Java checks |
| 09 | [AWS generative AI](aws_genai/README.md) | Bedrock Converse adapter, model allowlist and guardrails | 6 tests |
| 10 | [LLMOps and observability](llmops/README.md) | Metrics and release gates | 8 tests |
| 11 | [AI system design](system_design/README.md) | Capacity planning and three design case studies | 5 tests |

## Pick a path for your role

| You are… | Read in this order |
|---|---|
| **A backend engineer** new to AI | 01 → 04 → 05 → 06 → 03 → 02 |
| **Building RAG** for internal documents | 01 → 07 → 02 → 10 |
| **A Java / Spring team** | 01 → 08 → 06 → 03 |
| **On AWS** | 01 → 09 → 06 → 10 |
| **Preparing for AI system-design interviews** | 01 → 11 → 03 → 02 → 07 |

## Reference architecture

Every module applies one rule: **the model proposes, deterministic code decides.** The runnable policy lab ([module 04](engine.py)) is the smallest version of it:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/policy-gate-dark.svg">
    <img src="assets/diagrams/policy-gate-light.svg" alt="Policy lab workflow: an untrusted model proposal (tool, ticket and evidence) goes to the policy engine; untrusted or missing evidence is denied; read_ticket is allowed and runs the scoped read; update_ticket is held for human review because writes need approval; any other tool is denied as not allowlisted" width="680">
  </picture>
</p>

Run it with `python engine.py`: one proposal of each kind prints `allow`, `review` and `deny`. The same shape scales up in the agentic AI, enterprise RAG, Java and AWS modules.

<sub>Made with [Archify](https://github.com/tt-a1i/archify); each step links to its line in [`engine.py`](engine.py) via [`assets/diagrams/policy-gate.archify.json`](assets/diagrams/policy-gate.archify.json).</sub>

<details>
<summary>Full request flow (text version)</summary>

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

</details>

## Design philosophy

- Treat model output as a **proposal, never an authorization**.
- Prefer **deterministic checks** for permissions, invariants and business rules.
- Measure outcomes with **reproducible evaluation cases**.
- Keep privileged operations behind **scoped, audited tool boundaries**.

## Scope and limitations

This is an educational v0.4 reference, not a production-ready agent runtime. The labs simulate identity and authorization; they do not implement real authentication, durable approval persistence or live LLM calls. Enterprise RAG implements offline lexical and character n-gram retrieval, not dense semantic vector search. Java AI is a standalone gateway, while Spring AI/Kafka are architecture blueprints. The Bedrock adapter is tested with a fake client; no live AWS request or deployment was performed. LLMOps metrics are offline. Evidence identifiers are illustrative; membership does not prove factual grounding. The original policy lab never executes a write; the agentic AI module demonstrates an approved write against a synthetic in-memory store.

## Go further: open-source tools built on these patterns

| | |
|---|---|
| 🛡️ [**TraceProof**](https://github.com/shariquefaizi94-beep/traceproof) | Verify what an AI agent actually did against an independent policy |
| 🔬 [**AgentDelta**](https://github.com/shariquefaizi94-beep/AgentDelta) | Find which configuration change broke an agent release |
| 🩺 [**RecoveryTwin AI**](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI) | Prove an AI-suggested incident fix is safe before production |
| 🔍 [**JarProof**](https://github.com/shariquefaizi94-beep/jarproof) | Prove what legacy Java code actually does |
| 🔁 [**MigrateProof**](https://github.com/shariquefaizi94-beep/migrateproof) | Prove an AI-assisted Java upgrade kept its behaviour |

## Contribute

New labs, test cases, corrections and translations are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Never publish credentials or customer data.

## Maintainer

**Sharique Faizi** · Backend and applied AI engineer · [GitHub](https://github.com/shariquefaizi94-beep) · [LinkedIn](https://www.linkedin.com/in/sharique-faizi)

MIT licensed. *AI may propose. Evidence must prove.*
