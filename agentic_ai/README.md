# Agentic AI Engineering

A hands-on module about tool-using agents, orchestration, trust boundaries and human review.

## Run the offline lab

From the playbook directory (Python 3.10+):

```bash
python -m agentic_ai.demo
python -m unittest -v test_agentic_ai
```

The demo uses an in-memory ticket store. A write cannot happen until an independent reviewer approves the exact proposal. Twelve tests cover read/write paths, unauthorized tools, resource scope, stale approvals, self-approval, rejection, budget exhaustion and dependency failure.

## Execution flow

```mermaid
flowchart TD
 P[Typed proposal] --> V{Scope and arguments valid?}
 V -->|No| D[Denied]
 V -->|Read| T[Execute scoped tool]
 V -->|Write| R[Pending review]
 R -->|Valid independent approval| T
 R -->|Reject or expire| D
 T --> A[Result and trace]
```

## From prototype to production

### LangGraph orchestration
Represent state explicitly, with conditional edges for read, review, deny and failure. Pause at a review node and resume only with authenticated approval. Use durable checkpointing and a unique workflow ID. Recheck authorization after resumption. Keep policy outside the model node.

### MCP tool integration
Expose narrow tools with explicit schemas, for example read-ticket and update-ticket. Map tool calls to authenticated resource scopes on the server; do not trust client-supplied principal or reviewer strings. Validate outputs and treat returned text as data, not instructions. A tool description is not an authorization rule.

### Multi-agent design
Use a supervisor to assign bounded tasks to specialist agents, each with limited tool access. Exchange typed proposals or evidence, not privileged credentials. Centralize state transitions and authorization. Stop on budget exhaustion or lack of progress. Prefer a single agent unless decomposition measurably improves quality.

### Human-in-the-loop
Bind approval to the operation, principal, resource and arguments. Verify a separate authenticated reviewer, expiration and current permissions. Persist approval consumption atomically with the execution claim. Use an operation-specific idempotency key and reconcile ambiguous side effects.

## What this lab does not implement

It is not a live LangGraph or MCP integration and does not call an LLM. The caller supplies synthetic identity and approval objects; no real authentication occurs. State, approvals, and demo deduplication are in memory only. The digest is illustrative, not a signed approval token or a globally unique operation ID. Production systems need durable concurrency control, unique operation IDs, tenant authorization, timeouts, secure persistence and audit storage.

[Back to the playbook](../README.md)
